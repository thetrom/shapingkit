---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

> Copied from [mattpocock/skills](https://github.com/mattpocock/skills) (`skills/productivity/grilling`, commit 8497ce4). MIT License, Copyright (c) 2026 Matt Pocock. The full notice is in `LICENSE.txt` in this folder. Changes in this kit: added the "In this kit" section.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## In this kit

- A fact you look up goes into `shaping/evidence.md` with its link and the date you checked it. Use a current online source or the repository. Never answer from memory alone, and never invent a fact to fill a gap: say what is unknown instead.
- If your tool cannot start a subagent, look the fact up yourself before you ask the round.
- A question only someone else can answer (a customer, a scientist, a buyer) is not the person's to decide. Note it, and offer the [to-questionnaire](../to-questionnaire/SKILL.md) skill at the end of the session.
