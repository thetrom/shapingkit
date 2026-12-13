---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.
disable-model-invocation: true
---

> Copied from [mattpocock/skills](https://github.com/mattpocock/skills) (`skills/engineering/grill-with-docs`, commit 8497ce4). MIT License, Copyright (c) 2026 Matt Pocock. The full notice is in `LICENSE.txt` in this folder. Changes in this kit: points to the two skills by file link instead of a tool call; added the "In this kit" section.

Read and follow two skills together for the whole session: [grilling](../grilling/SKILL.md) runs the interview, and [domain-modeling](../domain-modeling/SKILL.md) writes the glossary and the decision records as the answers land.

## In this kit

This is the anchor of the shaping flow. Every later document (PISB, PRFAQ, six-pager) uses the terms and decisions it produces.

- Write terms to `shaping/GLOSSARY.md` and decisions to `shaping/adr/NNNN-slug.md` the moment they settle. Do not batch them up for the end.
- After each round, add one line to `shaping/grilling-log.md`: the date, the round number, the decisions made (with ADR numbers) and the terms added or changed. The person reads this log to see what moved.
- When an answer depends on a fact, look the fact up in a current online source or in the repository, and add it to `shaping/evidence.md` with its link and the date you checked it. Never answer a fact question from memory.
- Mark each decision as a one-way door (hard to undo) or a two-way door (easy to undo) in the ADR status line. Spend questions on the one-way doors.
- Watch for overloaded words: a word that means different things to different readers (for example in different industries) gets a glossary entry with the meaning you chose and the words to avoid.
- Stop a round at the frontier. Five to eight numbered questions with a recommended answer each is a good round. More than that buries the person.

