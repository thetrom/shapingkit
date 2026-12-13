---
name: shaping-six-pager
description: Write the six-pager (an Amazon-style narrative memo for a decision meeting) in shaping/six-pager.md, section by section with the author. Use after the PRFAQ, or when someone asks for a six-pager, a narrative memo or a business case.
argument-hint: "[section number or name]"
---

# Write the six-pager

## Before you write

1. Read `shaping/prfaq.md`, `shaping/pisb.md`, `shaping/GLOSSARY.md`, `shaping/adr/`, `shaping/evidence.md`, `shaping/style-guide.md` and `shaping/voice.md`.
2. Agree the outline with the person. Start from the sections in the template and change them to fit the decision the memo asks for. For example, a solo founder with no team may replace a hiring plan with "Where we invest".
3. List the sections that need facts `evidence.md` does not have. Each becomes a research question for `shaping-research`, run in a separate session. Do not research inside the writing session.

## Steps, one section at a time

1. Agree the section's spine with `shaping-spine`.
2. Draft the section in the PRFAQ's voice. Use the same reference numbers and reference style, and continue the numbering in Appendix A.
3. Use Strong and OK facts only. Write a competitor claim with its date and scope ("As of [month year], we found no product that ..."), and add the search to Appendix B.
4. Leave blanks such as `[funding]` or `[number]` for figures the author has not set. Never invent them.
5. Show the section. When the person approves it, mark it "approved" with the date in "Working notes", and go to the next section.
6. Run `python tools/shaping_check.py` after each section.

## Appendices

Add only what the memo needs: references, how you checked "we found no", the FAQ, the revenue math, a customer interview guide, what it looks like, and the glossary. The revenue math shows every input and where it came from.
