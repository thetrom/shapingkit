# Changelog

Product repositories record the kit version they started from in `shaping/shaping.yaml` (`kit_version`).

Version numbers: a major change (1.0 to 2.0) changes file names, IDs or required fields, so existing folders need edits. A minor change (1.0 to 1.1) adds optional sections, rules that only warn, or new skills. A patch (1.0.0 to 1.0.1) fixes wording.

## 0.1.0 (2026-12-13)

First version.

- The shaping flow: set up, grill with docs, PISB, PRFAQ, six-pager, with research, spines and voice at any step.
- Templates: manifest, style guide, voice, spines, glossary, decision record, grilling log, evidence bank, research fact pack, PISB, PRFAQ and six-pager.
- Skills: shaping-start, shaping-research, shaping-spine, shaping-voice, shaping-pisb, shaping-prfaq, shaping-six-pager, shaping-check, shaping-to-handoff.
- Skills copied from github.com/mattpocock/skills (MIT License, commit 8497ce4) and adapted for GitHub Copilot: grill-with-docs, grilling, domain-modeling, retro, wayfinder, to-questionnaire, wait-what, writing-for-agents.
- Custom agent: shaping-reader (read-only cold reader).
- `tools/shaping_check.py` with the rules in QUALITY-BAR.md, and tests.
- The glossary, decision records and evidence bank use the formats the handoff kit imports.
