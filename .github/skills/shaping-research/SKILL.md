---
name: shaping-research
description: Research one question against current online sources and write a fact pack in shaping/research/, kept apart from the prose. Use when a document needs facts, numbers, competitors or market data, or when someone asks to research, fact-check or find sources.
argument-hint: "[the research question]"
---

# Write a fact pack

Research runs apart from the writing. The writer reads the fact pack, not the search results. Run this in a separate session or a subagent with a fresh context when you can.

## Steps

1. Restate the question in one sentence, and the document and section it serves. If the person gave more than one question, write one fact pack per question.
2. Read `shaping/evidence.md` so you do not repeat facts it already holds. Read `shaping/GLOSSARY.md` for the terms.
3. Search current online sources. Open every page you use. Prefer primary sources: filings, company releases, peer-reviewed papers, official statistics. Follow each claim back to the source that owns it.
4. Copy `templates/research/fact-pack.md` to `shaping/research/YYYY-MM-DD-short-topic.md` and fill it in:
   - Number entries FCT-### after the highest number in any fact pack.
   - For each entry: the source, the link, the source date, the sentence before, the claim with exact numbers, the sentence after, the strength and the sponsor. Paraphrase closely. Do not copy long passages.
   - Strength: Strong (primary filing, company release, peer-reviewed), OK (trade press reporting a named survey), Weak (vendor or market-research press release, second-hand, or old).
   - Mark an entry that changes a fact in `evidence.md` with "UPDATE EVD-###".
   - Fill in "Search scope" and "Not found". A "we found no" claim in a document needs both.
   - List the few facts the writer will most likely want under "Top facts".
5. Never fill a gap with a fact from memory, and never invent a number, a quote or a source. Write what you could not find under "Not found".
6. Run `python tools/shaping_check.py` and fix the errors in the fact pack.

## Stop and show the person

- The fact pack's path and its "Top facts".
- Entries marked Weak, and every "UPDATE EVD-###".
- What you could not find.

The writer moves each fact it uses into `shaping/evidence.md` as an EVD-### with "From: FCT-###". This skill does not edit `evidence.md`, except to add a line under "Corrections" when a fact pack shows an existing fact is wrong. Tell the person when you do that.
