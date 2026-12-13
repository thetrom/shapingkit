"""Tests for tools/shaping_check.py. Run: python -m unittest discover -s tools/tests"""
import datetime as dt
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import shaping_check as sc  # noqa: E402

TODAY = dt.date(2026, 12, 13)


def fm(status="draft", extra=""):
    return f"---\nid: X\ntitle: X\nstatus: {status}\nowner:\nreviewed_by:\nreviewed_on:\n{extra}---\n\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.dir = self.tmp / "shaping"
        shutil.copytree(ROOT / "templates", self.dir)
        (self.dir / "README.md").unlink()
        (self.dir / "adr" / "0000-template.md").unlink()
        (self.dir / "shaping.yaml").write_text("product: Kettle\nkit_version: 0.1.0\n")
        (self.dir / "GLOSSARY.md").write_text(
            "# Kettle\n\nA café stock app.\n\nStatus: draft, 2026-03-01.\n\n## Language\n\n"
            "**Reorder**:\nA request for more of one **Stock item**.\n_Avoid_: top-up, refill\n\n"
            "**Stock item**:\nOne thing a café sells or uses.\n_Avoid_: product\n")
        (self.dir / "adr" / "0001-suggest-only.md").write_text(
            "# Reorders are suggested, never sent\n\nStatus: accepted (2026-03-04). Two-way door.\n\nOwners send each order.\n")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, name, text):
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def run_check(self, **kw):
        return sc.run(self.dir, False, today=TODAY, **kw)

    def rules(self, rep, severity=None, file=None):
        return [f.rule for f in rep.findings
                if (severity is None or f.severity == severity) and (file is None or f.file == file)]


class TestTemplates(unittest.TestCase):
    def test_kit_templates_pass(self):
        rep = sc.run(ROOT / "templates", True, today=TODAY)
        self.assertEqual([f for f in rep.findings if f.severity != "warning"], [])


class TestStatus(Base):
    def test_fresh_copy_passes_with_todo(self):
        rep = self.run_check()
        self.assertNotIn("error", [f.severity for f in rep.findings])
        self.assertIn("P1", self.rules(rep, "todo", "pisb.md"))

    def test_ready_with_placeholders_is_error(self):
        text = (self.dir / "pisb.md").read_text().replace("status: draft", "status: ready")
        text = text.replace("reviewed_by:", "reviewed_by: Ana").replace("reviewed_on:", "reviewed_on: 2026-12-01")
        self.write("pisb.md", text)
        rep = self.run_check()
        self.assertIn("P1", self.rules(rep, "error", "pisb.md"))
        self.assertIn("P2", self.rules(rep, "error", "pisb.md"))

    def test_ready_needs_reviewer(self):
        self.write("voice.md", fm("ready") + "# Voice\n\nPlain.\n")
        rep = self.run_check()
        self.assertIn("F2", self.rules(rep, "error", "voice.md"))

    def test_missing_front_matter(self):
        self.write("spines.md", "# Spines\n")
        self.assertIn("F1", self.rules(self.run_check(), "error", "spines.md"))

    def test_manifest_must_be_flat(self):
        (self.dir / "shaping.yaml").write_text("product: Kettle\nkit_version: 0.1.0\nteam:\n  - Ana\n")
        self.assertIn("M3", self.rules(self.run_check(), "error"))

    def test_manifest_comment_and_url(self):
        (self.dir / "shaping.yaml").write_text("product: Kettle   # name\nkit_version: 0.1.0\nkit_source: https://example.org/x#y\n")
        self.assertNotIn("M3", self.rules(self.run_check()))
        self.assertNotIn("M2", self.rules(self.run_check()))


class TestEvidence(Base):
    def entry(self, eid="EVD-001", source="https://example.org", checked="2026-12-01", strength="OK", context="Before. **Claim.** After."):
        return f"### {eid} A fact\nSource: {source}\nChecked on: {checked}\nStrength: {strength}\nSponsor: independent\nContext: {context}\n\n"

    def test_good_entry(self):
        self.write("evidence.md", fm() + "# Evidence bank\n\n" + self.entry() + "## Corrections\n\n- None yet.\n")
        self.assertEqual(self.rules(self.run_check(), file="evidence.md"), [])

    def test_missing_fields_are_todo_in_draft(self):
        self.write("evidence.md", fm() + "# Evidence bank\n\n" + self.entry(source="memory", checked="", strength="Great"))
        rules = self.rules(self.run_check(), "todo", "evidence.md")
        self.assertEqual(rules.count("E1"), 3)

    def test_duplicate_id_is_error(self):
        self.write("evidence.md", fm() + "# Evidence bank\n\n" + self.entry() + self.entry())
        self.assertIn("I1", self.rules(self.run_check(), "error", "evidence.md"))

    def test_old_fact_warns(self):
        self.write("evidence.md", fm() + "# Evidence bank\n\n" + self.entry(checked="2025-01-01"))
        self.assertIn("E3", self.rules(self.run_check(), "warning", "evidence.md"))

    def test_derived_source_ok(self):
        self.write("evidence.md", fm() + "# Evidence bank\n\n" + self.entry(source="Derived from EVD-002 and EVD-003"))
        self.assertNotIn("E1", self.rules(self.run_check(), file="evidence.md"))


class TestFactPacks(Base):
    def pack(self, fid="FCT-001", link="https://example.org", strength="Strong"):
        return (f"### {fid} A claim\nSource: X\nLink: {link}\nSource date: 2026-11-01\nBefore: a\n"
                f"Claim: 9% of milk\nAfter: b\nStrength: {strength}\nSponsor: independent\n\n")

    def test_duplicate_across_packs(self):
        self.write("research/2026-12-01-a.md", fm() + "# Fact pack\n\n" + self.pack())
        self.write("research/2026-12-02-b.md", fm() + "# Fact pack\n\n" + self.pack())
        self.assertIn("I1", self.rules(self.run_check(), "error"))

    def test_bad_link_and_strength(self):
        self.write("research/2026-12-01-a.md", fm() + "# Fact pack\n\n" + self.pack(link="none", strength="Medium"))
        self.assertEqual(self.rules(self.run_check(), "todo", "research/2026-12-01-a.md").count("E2"), 2)


class TestReferences(Base):
    def test_cited_without_entry(self):
        self.write("prfaq.md", fm() + "# P\n\n## Press release\n\nCafés waste 9% of milk [1, 2].\n\n"
                   "## References\n\n**[1]** Survey. https://example.org Before. **Claim.** After.\n")
        rep = self.run_check()
        msgs = [f.message for f in rep.findings if f.rule == "R1"]
        self.assertEqual(len(msgs), 1)
        self.assertIn("[2]", msgs[0])

    def test_entry_never_cited(self):
        self.write("six-pager.md", fm() + "# S\n\n## 1. Introduction\n\nCafés waste milk [1].\n\n"
                   "## Appendix A. References\n\n**[1]** A. https://a.org\n\n**[2]** B. https://b.org\n")
        self.assertIn("R2", self.rules(self.run_check(), "warning", "six-pager.md"))

    def test_markdown_link_text_is_not_a_citation(self):
        self.write("prfaq.md", fm() + "# P\n\n## Press release\n\nSee [3](https://example.org).\n\n## References\n\n")
        self.assertNotIn("R1", self.rules(self.run_check()))


class TestStyle(Base):
    def test_flagged_words_and_patterns(self):
        body = ("# P\n\n## Problem\n\nKettle will revolutionize cafés. Owners leverage it daily.\n"
                "It isn't just an app \u2014 it helps.\nOwners count; then order.\n")
        self.write("pisb.md", fm() + body)
        rules = self.rules(self.run_check(), "warning", "pisb.md")
        for r in ("S1", "S2", "S3", "S5"):
            self.assertIn(r, rules)

    def test_long_sentence(self):
        long = " ".join(["word"] * 30) + "."
        self.write("pisb.md", fm() + f"# P\n\n## Problem\n\n{long}\n")
        self.assertIn("S4", self.rules(self.run_check(), "warning", "pisb.md"))

    def test_guidance_code_and_working_notes_skipped(self):
        body = ("# P\n\n> This will revolutionize the draft.\n\n```\nseamless\n```\n\n"
                "## Working notes\n\nA robust note.\n")
        self.write("prfaq.md", fm() + body)
        self.assertNotIn("S1", self.rules(self.run_check(), file="prfaq.md"))

    def test_no_false_match_inside_words(self):
        self.write("pisb.md", fm() + "# P\n\n## Problem\n\nThe owner eats breakfast before opening.\n")
        self.assertNotIn("S1", self.rules(self.run_check(), file="pisb.md"))


class TestGlossaryAndDecisions(Base):
    def test_duplicate_term(self):
        text = (self.dir / "GLOSSARY.md").read_text() + "\n**Reorder**:\nAgain.\n"
        self.write("GLOSSARY.md", text)
        self.assertIn("G2", self.rules(self.run_check(), "error"))

    def test_avoid_words_only_with_terms_flag(self):
        self.write("pisb.md", fm() + "# P\n\n## Problem\n\nOwners refill the fridge.\n")
        self.assertNotIn("G5", self.rules(self.run_check()))
        self.assertIn("G5", self.rules(self.run_check(terms=True)))

    def test_adr_name_and_duplicates(self):
        self.write("adr/0001-other.md", "# Other\n\nStatus: proposed.\n")
        self.write("adr/Bad Name.md", "# Bad\n")
        rules = self.rules(self.run_check(), "error")
        self.assertIn("A2", rules)
        self.assertIn("A1", rules)

    def test_adr_status_line(self):
        self.write("adr/0002-no-status.md", "# No status\n\nText.\n")
        self.assertIn("A4", self.rules(self.run_check(), "warning"))

    def test_adr_gap_warns(self):
        self.write("adr/0003-gap.md", "# Gap\n\nStatus: accepted.\n")
        self.assertIn("A5", self.rules(self.run_check(), "warning"))


if __name__ == "__main__":
    unittest.main()
