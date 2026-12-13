#!/usr/bin/env python3
"""Check a shaping folder against the quality bar in QUALITY-BAR.md.

Uses only the Python standard library (3.9+). It changes nothing, so it is safe to run
at any time and as often as you like.

Usage:
    python tools/shaping_check.py               # check shaping/ (product repository)
    python tools/shaping_check.py --templates   # check templates/ (kit repository)
    python tools/shaping_check.py --json        # findings as JSON
    python tools/shaping_check.py --dir PATH    # check another folder
    python tools/shaping_check.py --terms       # also list glossary "Avoid" words used in the prose

Severity:
    error    fails the run. Only documents marked `ready` get errors for gaps,
             plus problems that are wrong at any stage (such as a duplicate ID).
    todo     a gap in a document still being written. Does not fail the run.
    warning  a hint for a person to judge. Does not fail the run.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

STATUSES = {"draft", "ready", "needs-revision"}
ADR_STATUSES = ("proposed", "accepted", "rejected", "superseded")
STRENGTHS = {"Strong", "OK", "Weak"}
PROSE_DOCS = {"pisb.md", "prfaq.md", "six-pager.md"}
REFERENCE_DOCS = {"prfaq.md", "six-pager.md"}
SKIP_SECTIONS = ("fictional example", "working notes", "references", "appendix a")
STALE_DAYS = 180
MAX_WORDS = 25

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CITE_RE = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")
REF_ENTRY_RE = re.compile(r"^\*\*\[(\d+)\]\*\*")
CONTRAST_RES = [
    re.compile(r"\bisn'?t just\b", re.I),
    re.compile(r"\bis not just\b", re.I),
    re.compile(r"\bit'?s not\b[^.]{1,40}[,;] it'?s\b", re.I),
    re.compile(r"\bnot [a-z]+(?: [a-z]+){0,3}, but\b", re.I),
]


@dataclass
class Finding:
    rule: str
    severity: str
    file: str
    line: int
    message: str


class Report:
    def __init__(self, root: Path):
        self.root = root
        self.findings: list[Finding] = []
        self.docs: dict[str, str] = {}  # relative path -> status

    def add(self, rule, severity, path: Path, line, message):
        self.findings.append(Finding(rule, severity, self.rel(path), line, message))

    def rel(self, path: Path) -> str:
        try:
            return path.relative_to(self.root).as_posix()
        except ValueError:
            return path.as_posix()

    def gap(self, status: str) -> str:
        return "error" if status == "ready" else "todo"


# ---------------------------------------------------------------- parsing helpers

def read(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def front_matter(lines: list[str]):
    """Return (fields, end_index) or (None, 0) when the file has no front matter."""
    if not lines or lines[0].strip() != "---":
        return None, 0
    fields = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return fields, i + 1
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            fields[k.strip()] = v.strip().strip('"')
    return None, 0


def prose_lines(lines: list[str], start: int = 0, skip=SKIP_SECTIONS):
    """Yield (line_number, text) for lines a reader sees.

    Skips front matter, fenced code, guidance lines that start with '>',
    headings, and sections whose heading starts with a name in `skip`.
    """
    in_fence = False
    skipping = False
    skip_level = 0
    for i in range(start, len(lines)):
        text = lines[i]
        s = text.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            level = len(m.group(1))
            name = m.group(2).strip().lower()
            if skipping and level <= skip_level:
                skipping = False
            if not skipping and any(name.startswith(x) for x in skip):
                skipping, skip_level = True, level
            continue
        if skipping or s.startswith(">") or not s:
            continue
        yield i + 1, text


def sections(lines: list[str]):
    """Yield (heading_text_lower, first_line_index, end_index) for every heading."""
    heads = [(i, re.match(r"^(#{1,6})\s+(.*)$", l.strip())) for i, l in enumerate(lines)]
    heads = [(i, len(m.group(1)), m.group(2).strip().lower()) for i, m in heads if m]
    for n, (i, level, name) in enumerate(heads):
        end = len(lines)
        for j, lv, _ in heads[n + 1:]:
            if lv <= level:
                end = j
                break
        yield name, i, end


def has_fictional_example(lines: list[str]) -> int:
    for i, l in enumerate(lines):
        if re.match(r"^##\s+Fictional example\s*$", l.strip()):
            return i + 1
    return 0


def entries(lines: list[str], prefix: str):
    """Yield (id, heading_line_number, fields) for '### PREFIX-### title' entries."""
    pat = re.compile(rf"^###\s+({prefix}-\d{{3}})\b(.*)$")
    in_fence = False
    current = None
    for i, l in enumerate(lines):
        if l.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = pat.match(l.strip())
        if m:
            if current:
                yield current
            current = (m.group(1), i + 1, {"_title": m.group(2).strip()})
            continue
        if l.startswith("#"):
            if current:
                yield current
            current = None
            continue
        if current and ":" in l and not l.startswith(">"):
            k, v = l.split(":", 1)
            current[2][k.strip().lower()] = v.strip()
    if current:
        yield current


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9$%][\w'$%.,/-]*", text)


def split_sentences(text: str) -> list[str]:
    text = re.sub(r"\[[^\]]*\]\([^)]*\)", "link", text)  # markdown links count as one word
    text = re.sub(r"https?://\S+", "link", text)
    text = text.replace("**", "").replace("__", "")
    text = re.sub(r"\b(e\.g|i\.e|etc|vs|approx|Dr|Mr|Ms|No|Inc|Ltd|St)\.", r"\1", text)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(\[*])", text) if s.strip()]


# ---------------------------------------------------------------- style word lists

def load_style_words(style_path: Path):
    """Read 'Name: a, b' lines under '## Words the check flags'. Returns (flags, swaps)."""
    flags, swaps = {}, {}
    if not style_path.exists():
        return flags, swaps
    lines = read(style_path)
    inside = False
    for l in lines:
        s = l.strip()
        if s.startswith("## "):
            inside = s.lower().startswith("## words the check flags")
            continue
        if not inside or s.startswith(">") or ":" not in s:
            continue
        name, rest = s.split(":", 1)
        items = [w.strip() for w in rest.split(",") if w.strip()]
        if name.strip().lower() == "swap":
            for it in items:
                if "=" in it:
                    a, b = it.split("=", 1)
                    swaps[a.strip().lower()] = b.strip()
        else:
            for it in items:
                flags[it.lower()] = name.strip()
    return flags, swaps


# ---------------------------------------------------------------- checks

def check_manifest(rep: Report, folder: Path, templates: bool):
    path = folder / "shaping.yaml"
    if not path.exists():
        rep.add("M1", "error", path, 0, "shaping.yaml is missing. Run the shaping-start skill.")
        return
    fields = {}
    for n, l in enumerate(read(path), 1):
        s = re.sub(r"(^|\s)#.*$", "", l).rstrip()
        if not s.strip():
            continue
        if l.startswith((" ", "\t")) or ":" not in s:
            rep.add("M3", "error", path, n, "Keep every line as flat 'key: value'.")
            continue
        k, v = s.split(":", 1)
        fields[k.strip()] = v.strip()
    if templates:
        return
    for key in ("product", "kit_version"):
        if not fields.get(key):
            rep.add("M2", "todo", path, 0, f"Fill in '{key}'.")


def check_front_matter(rep: Report, path: Path, lines: list[str], templates: bool) -> str:
    fm, _ = front_matter(lines)
    if fm is None:
        rep.add("F1", "error", path, 1, "Front matter is missing (id, title, status).")
        rep.docs[rep.rel(path)] = "?"
        return "draft"
    status = fm.get("status", "")
    for key in ("id", "title"):
        if not fm.get(key):
            rep.add("F1", "error", path, 1, f"Front matter has no '{key}'.")
    if status not in STATUSES:
        rep.add("F1", "error", path, 1, f"status must be one of {', '.join(sorted(STATUSES))}, not '{status}'.")
        status = "draft"
    if templates and status != "draft":
        rep.add("F1", "error", path, 1, "Templates must have status: draft.")
    if status == "ready" and not (fm.get("reviewed_by") and fm.get("reviewed_on")):
        rep.add("F2", "error", path, 1, "A ready document needs reviewed_by and reviewed_on. Only a person sets ready.")
    rep.docs[rep.rel(path)] = status
    return status


def check_placeholders(rep: Report, path: Path, lines: list[str], status: str):
    count, first = 0, 0
    for n, text in prose_lines(lines, skip=("fictional example",)):
        if "[Fill in" in text:
            count += 1
            first = first or n
    for i, l in enumerate(lines):
        if re.match(r"^#{1,6}\s.*\[Fill in", l):
            count += 1
            first = first or i + 1
    if count:
        rep.add("P1", rep.gap(status), path, first, f"{count} placeholder(s) '[Fill in ...]' left.")
    n = has_fictional_example(lines)
    if n:
        rep.add("P2", rep.gap(status), path, n, "Delete the 'Fictional example' section once the file has real content.")


def check_style(rep: Report, path: Path, lines: list[str], flags, swaps):
    long_lines = []
    for n, text in prose_lines(lines):
        if text.lstrip().startswith("|") and set(text.replace("|", "").strip()) <= set("-: "):
            continue
        low = text.lower()
        for w, group in flags.items():
            if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", low):
                rep.add("S1", "warning", path, n, f"'{w}' ({group}). See the style guide.")
        for w, better in swaps.items():
            if re.search(rf"(?<![\w-]){re.escape(w)}\w*", low):
                rep.add("S1", "warning", path, n, f"'{w}': use '{better}'.")
        if "\u2014" in text:
            rep.add("S2", "warning", path, n, "Em dash. Use two sentences.")
        if ";" in re.sub(r"&\w+;", "", text) and not text.lstrip().startswith("|"):
            rep.add("S3", "warning", path, n, "Semicolon. Use two sentences.")
        for rx in CONTRAST_RES:
            if rx.search(text):
                rep.add("S5", "warning", path, n, "Contrast used for effect ('not X, but Y'). Say what it does.")
                break
        if not text.lstrip().startswith("|"):
            for sent in split_sentences(text.strip().lstrip("-*0123456789. ")):
                if len(words(sent)) > MAX_WORDS:
                    long_lines.append(n)
    if long_lines:
        shown = ", ".join(str(x) for x in sorted(set(long_lines))[:12])
        more = " ..." if len(set(long_lines)) > 12 else ""
        rep.add("S4", "warning", path, long_lines[0],
                f"{len(long_lines)} sentence(s) over {MAX_WORDS} words, on lines {shown}{more}.")


def check_glossary(rep: Report, folder: Path, templates: bool):
    path = folder / "GLOSSARY.md"
    if not path.exists():
        rep.add("G1", "error", path, 0, "GLOSSARY.md is missing.")
        return {}
    lines = read(path)
    rep.docs[rep.rel(path)] = "glossary"
    avoid = {}
    terms = {}
    in_fence = False
    for i, l in enumerate(lines):
        s = l.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^\*\*(.+?)\*\*:?\s*$", s)
        if m:
            term = m.group(1).strip()
            if "[Fill in" in term:
                continue
            if term.lower() in terms:
                rep.add("G2", "error", path, i + 1, f"Term '{term}' is defined twice (also line {terms[term.lower()]}).")
            terms[term.lower()] = i + 1
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            if not nxt or nxt.startswith(("**", "_Avoid_", "#")):
                rep.add("G3", "todo", path, i + 1, f"Term '{term}' has no definition.")
            continue
        m = re.match(r"^_?Avoid_?:\s*(.*)$", s)
        if m:
            for w in m.group(1).split(","):
                w = w.strip().strip(".")
                if w and "[Fill in" not in w:
                    avoid[w.lower()] = i + 1
    if not templates:
        if not terms:
            rep.add("G1", "todo", path, 0, "The glossary has no terms yet. Run grill-with-docs.")
        if not any(re.match(r"^Status:", l.strip()) for l in lines):
            rep.add("G4", "warning", path, 0, "Add a 'Status: draft, YYYY-MM-DD' line under the description.")
        check_placeholders(rep, path, lines, "draft")
    return {w: t for w, t in avoid.items() if w not in terms}


def check_adrs(rep: Report, folder: Path, templates: bool):
    adr_dir = folder / "adr"
    if not adr_dir.exists():
        if not templates:
            rep.add("A1", "todo", adr_dir, 0, "No decisions yet. grill-with-docs creates shaping/adr/ with the first one.")
        return
    seen = {}
    for path in sorted(adr_dir.glob("*.md")):
        m = re.match(r"^(\d{4})-[a-z0-9][a-z0-9-]*\.md$", path.name)
        if not m:
            rep.add("A1", "error", path, 0, "Name decision records NNNN-short-name.md (lowercase, hyphens).")
            continue
        num = m.group(1)
        if num == "0000" and not templates:
            rep.add("A1", "todo", path, 0, "Delete the template 0000-template.md from shaping/adr/.")
            continue
        if num in seen:
            rep.add("A2", "error", path, 0, f"Number {num} is used twice (also {seen[num]}).")
        seen[num] = path.name
        lines = read(path)
        rep.docs[rep.rel(path)] = "decision"
        if not lines or not lines[0].startswith("# "):
            rep.add("A3", "error", path, 1, "The first line must be '# <the decision>'.")
        status_line = next((l for l in lines[:8] if l.strip().lower().startswith("status:")), "")
        if not status_line:
            rep.add("A4", "warning", path, 0, "Add a status line under the title, for example 'Status: accepted (2026-12-12).'")
        elif not any(s in status_line.lower() for s in ADR_STATUSES):
            rep.add("A4", "warning", path, 0, f"Status should start with one of: {', '.join(ADR_STATUSES)}.")
        if not templates:
            check_placeholders(rep, path, lines, "draft")
    nums = sorted(int(n) for n in seen if n != "0000")
    for a, b in zip(nums, nums[1:]):
        if b != a + 1:
            rep.add("A5", "warning", adr_dir, 0, f"Numbers jump from {a:04d} to {b:04d}. Never reuse a number, but check nothing was lost.")


def check_evidence(rep: Report, path: Path, lines: list[str], status: str, today: dt.date):
    ids = {}
    for eid, n, f in entries(lines, "EVD"):
        if "[Fill in" in f.get("_title", ""):
            continue
        if eid in ids:
            rep.add("I1", "error", path, n, f"{eid} is used twice (also line {ids[eid]}).")
        ids[eid] = n
        src = f.get("source", "")
        if not (re.search(r"https?://", src) or src.lower().startswith("derived") or "/" in src):
            rep.add("E1", rep.gap(status), path, n, f"{eid}: Source needs a link, a file path, or 'Derived from EVD-###'.")
        checked = f.get("checked on", "")
        if not DATE_RE.match(checked):
            rep.add("E1", rep.gap(status), path, n, f"{eid}: 'Checked on' must be a date (YYYY-MM-DD).")
        else:
            try:
                age = (today - dt.date.fromisoformat(checked)).days
                if age > STALE_DAYS:
                    rep.add("E3", "warning", path, n, f"{eid}: checked {age} days ago. Check it again before you use it.")
            except ValueError:
                rep.add("E1", rep.gap(status), path, n, f"{eid}: 'Checked on' is not a real date.")
        if f.get("strength") not in STRENGTHS:
            rep.add("E1", rep.gap(status), path, n, f"{eid}: Strength must be Strong, OK or Weak.")
        if not f.get("context") or "[Fill in" in f.get("context", ""):
            rep.add("E1", rep.gap(status), path, n, f"{eid}: add the Context (before, claim, after).")
    return set(ids)


def check_fact_pack(rep: Report, path: Path, lines: list[str], status: str, seen: dict):
    for fid, n, f in entries(lines, "FCT"):
        if "[Fill in" in f.get("_title", ""):
            continue
        if fid in seen:
            rep.add("I1", "error", path, n, f"{fid} is used twice (also {seen[fid]}).")
        seen[fid] = f"{rep.rel(path)}:{n}"
        if not re.search(r"https?://", f.get("link", "")):
            rep.add("E2", rep.gap(status), path, n, f"{fid}: Link must be a web address.")
        if not DATE_RE.match(f.get("source date", "")):
            rep.add("E2", rep.gap(status), path, n, f"{fid}: 'Source date' must be a date (YYYY-MM-DD).")
        if not f.get("claim"):
            rep.add("E2", rep.gap(status), path, n, f"{fid}: add the Claim.")
        if f.get("strength") not in STRENGTHS:
            rep.add("E2", rep.gap(status), path, n, f"{fid}: Strength must be Strong, OK or Weak.")


def check_references(rep: Report, path: Path, lines: list[str], status: str):
    cited = {}
    for n, text in prose_lines(lines):
        clean = re.sub(r"\[[^\]]*\]\([^)]*\)", "", text)
        for m in CITE_RE.finditer(clean):
            for num in m.group(1).split(","):
                cited.setdefault(int(num), n)
    defined = {}
    for name, start, end in sections(lines):
        if name.startswith("references") or name.startswith("appendix a"):
            in_fence = False
            for i in range(start + 1, end):
                s = lines[i].strip()
                if s.startswith("```"):
                    in_fence = not in_fence
                    continue
                m = REF_ENTRY_RE.match(s)
                if m and not in_fence:
                    num = int(m.group(1))
                    if num in defined:
                        rep.add("R3", "error", path, i + 1, f"Reference [{num}] is defined twice.")
                    defined[num] = i + 1
                    if "[Fill in" not in s and not re.search(r"https?://", " ".join(lines[i:i + 3])):
                        rep.add("R4", "warning", path, i + 1, f"Reference [{num}] has no link.")
    for num, n in sorted(cited.items()):
        if num not in defined:
            rep.add("R1", rep.gap(status), path, n, f"[{num}] is cited but has no entry under References.")
    for num, n in sorted(defined.items()):
        if num not in cited and "[Fill in" not in lines[n - 1]:
            rep.add("R2", "warning", path, n, f"Reference [{num}] is never cited.")


def check_avoided_terms(rep: Report, path: Path, lines: list[str], avoid: dict):
    hits = {}
    for n, text in prose_lines(lines):
        low = text.lower()
        for w in avoid:
            if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", low):
                hits.setdefault(w, []).append(n)
    for w, ns in sorted(hits.items()):
        shown = ", ".join(str(x) for x in ns[:8]) + (" ..." if len(ns) > 8 else "")
        rep.add("G5", "warning", path, ns[0], f"'{w}' is on the glossary's Avoid list ({len(ns)} line(s): {shown}).")


# ---------------------------------------------------------------- main

def run(folder: Path, templates: bool, today: dt.date | None = None, terms: bool = False) -> Report:
    today = today or dt.date.today()
    rep = Report(folder)
    if not folder.exists():
        rep.add("M1", "error", folder, 0, f"{folder} does not exist. Run the shaping-start skill.")
        return rep
    check_manifest(rep, folder, templates)
    avoid = check_glossary(rep, folder, templates)
    check_adrs(rep, folder, templates)
    flags, swaps = load_style_words(folder / "style-guide.md")
    if not flags and not swaps:
        rep.add("S0", "warning", folder / "style-guide.md", 0, "No 'Words the check flags' section found. Style words are not checked.")
    fact_ids = {}
    for path in sorted(folder.rglob("*.md")):
        relp = path.relative_to(folder)
        if relp.parts[0] in ("adr", "questionnaires", "wayfinder") or path.name in ("GLOSSARY.md", "GLOSSARY-MAP.md", "README.md"):
            continue
        lines = read(path)
        status = check_front_matter(rep, path, lines, templates)
        if not templates:
            check_placeholders(rep, path, lines, status)
        if path.name == "evidence.md":
            check_evidence(rep, path, lines, status, today)
        if relp.parts[0] == "research":
            check_fact_pack(rep, path, lines, status, fact_ids)
        if path.name in REFERENCE_DOCS:
            check_references(rep, path, lines, status)
        if path.name in PROSE_DOCS:
            check_style(rep, path, lines, flags, swaps)
            if terms:
                check_avoided_terms(rep, path, lines, avoid)
    return rep


def print_report(rep: Report):
    counts = {}
    for f in rep.findings:
        c = counts.setdefault(f.file, {"error": 0, "todo": 0, "warning": 0})
        c[f.severity] += 1
    files = sorted(set(rep.docs) | set(counts))
    print(f"Shaping check: {rep.root}")
    print()
    print(f"{'Document':<42} {'Status':<15} {'Errors':>6} {'To do':>6} {'Warn':>6}")
    print("-" * 79)
    for name in files:
        c = counts.get(name, {"error": 0, "todo": 0, "warning": 0})
        print(f"{name:<42} {rep.docs.get(name, '-'):<15} {c['error']:>6} {c['todo']:>6} {c['warning']:>6}")
    print()
    for sev, label in (("error", "ERROR"), ("todo", "TO DO"), ("warning", "WARN")):
        items = [f for f in rep.findings if f.severity == sev]
        if not items:
            continue
        print(f"{label} ({len(items)})")
        for f in items:
            where = f"{f.file}:{f.line}" if f.line else f.file
            print(f"  [{f.rule}] {where}  {f.message}")
        print()
    errors = sum(1 for f in rep.findings if f.severity == "error")
    print("Result: " + ("FAIL" if errors else "PASS") + f" ({errors} error(s))")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--templates", action="store_true", help="check templates/ in the kit repository")
    ap.add_argument("--dir", help="folder to check (default: shaping/, or templates/ with --templates)")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    ap.add_argument("--terms", action="store_true", help="also list words from the glossary's Avoid lists used in the PISB, PRFAQ and six-pager")
    args = ap.parse_args(argv)
    folder = Path(args.dir) if args.dir else Path("templates" if args.templates else "shaping")
    rep = run(folder, args.templates, terms=args.terms)
    if args.json:
        print(json.dumps({"documents": rep.docs, "findings": [asdict(f) for f in rep.findings]}, indent=2))
    else:
        print_report(rep)
    return 1 if any(f.severity == "error" for f in rep.findings) else 0


if __name__ == "__main__":
    sys.exit(main())
