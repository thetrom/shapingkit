---
name: shaping-prfaq
description: Write the PRFAQ (press release and FAQ, Amazon style, working backwards from the customer) in shaping/prfaq.md, one section at a time. Use after the PISB is agreed, or when someone asks for a press release, a PRFAQ or the FAQ.
---

# Write the PRFAQ

The PRFAQ is internal. The release is written as the real release on launch day, so readers can judge the product as a customer would.

## Before you write

1. Read `shaping/pisb.md`, `shaping/GLOSSARY.md`, `shaping/adr/`, `shaping/evidence.md`, `shaping/style-guide.md`, `shaping/voice.md` and `shaping/spines.md`.
2. Write a short brief at the top of "Working notes": the reader, the planned paragraphs and the PISB part each carries, the facts each needs (EVD-###), and which ADR answers each hard question in the FAQ. Show it to the person.
3. Agree the release's spine with `shaping-spine`.

## Steps

1. Draft the release, then the customer FAQ, then the internal FAQ. Show each one and wait for the person before the next.
2. In the release:
   - Write it as a real release: headline, subheading, dateline, body, a customer quote, a leader quote, "How to start", the boilerplate, the media contact and `###`. Use fictional names for people and customers, and keep the list of what is fictional in "Working notes".
   - Say what the product does. Put limits, scope and technical detail in the FAQ.
   - Keep hedges and labels such as "(estimate)", "(target)" or "illustrative" out of the release text. Keep them in "Working notes" and in `evidence.md`.
   - Put a reference number [n] after each fact. Number references in order of first use.
3. In the FAQ, start each answer with the answer. Point to the ADR behind each decision.
4. Build "References" from `evidence.md`: the source, the link, and the passage with the claim in bold.
5. Fill in the PISB map in "Working notes".
6. Run `python tools/shaping_check.py`. Fix reference numbers with no entry, entries no one cites, and flagged words.

## Stop and show the person

- The section you drafted.
- Facts you needed and did not have.
- Hard questions the FAQ cannot answer yet. Each one is a new grilling question or a research question.
