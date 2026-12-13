---
name: shaping-check
description: Run the shaping check and explain what is missing or broken, most serious first. Use when someone asks for status, progress, what is left, or whether a document is ready.
---

# Check the shaping folder

## Steps

1. Run `python tools/shaping_check.py`. In the kit repository, run `python tools/shaping_check.py --templates`. Add `--json` when you need the findings as data.
2. Read `QUALITY-BAR.md` for what each rule means.

## Report to the person

1. **Progress:** each document, its status, and its count of errors, to-do items and warnings.
2. **Errors first**, grouped by document. Errors only come from documents marked `ready`. Say what is wrong in plain words and the fix.
3. **To do**, grouped by document, with a count. Name the few that block the most other work: a missing glossary term, a fact with no source, a reference number with no entry.
4. **Warnings**, grouped by rule, with a count. List the few that matter most. Style warnings are hints: a person decides.
5. **What the script cannot check:** the questions under "What a person checks" in `QUALITY-BAR.md`.

Do not fix anything in this skill. Offer the skill that fixes the biggest gap: `shaping-voice` for style, `shaping-research` for facts, `grill-with-docs` for terms and decisions.
