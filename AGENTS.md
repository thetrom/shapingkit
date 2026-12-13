# AGENTS.md

Rules for any coding agent (and any person) working in this repository.

## What this repository is

The shaping kit: templates, skills and a check script for shaping a product idea before it is handed to a build team. Shaping turns an idea into a glossary, decision records, a PISB, a PRFAQ and a six-pager, all backed by vetted evidence. The outputs feed Part A (Proof) and Part B (Build spec) of the handoff kit (https://github.com/thetrom/handoffkit).

There are two kinds of repository:

- **The kit repository** (`templates/` is filled in, `shaping/` is empty). Change templates, skills and the check here. Never put product content here.
- **A product repository** made from the kit. The shaping documents live in `shaping/`. `shaping/shaping.yaml` records which kit version they came from.

## The flow

Work in this order. Each step uses what the steps before it produced.

| Step | Skill | Writes |
| --- | --- | --- |
| 0. Set up | `shaping-start` | `shaping/`, the manifest, the readers |
| 1. Grill the idea | `grill-with-docs` | `GLOSSARY.md`, `adr/`, `grilling-log.md` |
| 2. State the argument | `shaping-pisb` | `pisb.md` |
| 3. Work backwards | `shaping-prfaq` | `prfaq.md` |
| 4. Make the case | `shaping-six-pager` | `six-pager.md` |
| Any time, in its own session | `shaping-research` | `research/`, then `evidence.md` |
| Before any prose | `shaping-spine` | `spines.md` |
| Any time | `shaping-voice` | `voice.md`, rewrites |
| Any time | `shaping-check` | Nothing. It reports. |
| At the end | `shaping-to-handoff` | The handoff package |

Grilling comes back at every step. When a draft needs a term or a decision that does not exist yet, go back to `grill-with-docs` for that question.

## Rules for agents

1. **The author decides. Agents draft.** The author is named in `shaping/shaping.yaml`. Put every decision to the author with your recommended answer. Never set `status: ready`. Only a person does that, and they add `reviewed_by` and `reviewed_on`.
2. **One section at a time.** Draft one part or section, show it, and wait for the author before the next. Agree the spine before the prose.
3. **Facts come from current sources.** Use only facts in `shaping/evidence.md`, or facts you check on a page you open, with its link and the date. Never write a fact from memory alone. Never invent a number, a quote, a customer or a source. When a fact is missing, write `[fact needed: ...]` and keep going.
4. **Keep research apart from writing.** Research runs in its own session or subagent with `shaping-research` and writes a fact pack. The writer reads the fact pack, not the search results.
5. **Ask few questions, in rounds.** Number the questions, give a recommended answer for each, and ask only what can be decided now. Five to eight questions is a good round.
6. **Write terms and decisions down at once.** A settled term goes into `GLOSSARY.md` and a settled decision into `adr/` in the same turn. Use glossary terms only.
7. **Record what the author prefers.** When the author rejects a line, a word or a frame, add it to `shaping/voice.md` with the date.
8. **Say what is unknown.** Label targets and estimates in working notes and in `evidence.md`. A competitor claim says "As of [month year], we found no ..." with the search scope.
9. **Keep guidance and examples out of finished documents.** Lines that start with `>` are template guidance. Delete the "Fictional example" section once a document has real content.

## Writing style

Follow `shaping/style-guide.md` and `shaping/voice.md` (in the kit repository, `templates/style-guide.md`). In short: answer first, name who does what, use active voice, write one idea per sentence, and put a number or a source behind every claim.

## Commands

```sh
python tools/shaping_check.py              # check shaping/ (any stage)
python tools/shaping_check.py --templates  # check templates/ (kit repository)
python tools/shaping_check.py --terms      # also list glossary "Avoid" words used in the prose
python tools/shaping_check.py --json       # findings as JSON
python -m unittest discover -s tools/tests # tests for the check script
```

Python 3.9 or later. No extra packages.

## Skills

| Skill | Use it to |
| --- | --- |
| `shaping-start` | Set up `shaping/` in a product repository |
| `grill-with-docs` | Interview the author about the idea and write the glossary and decisions as answers settle (the anchor) |
| `grilling`, `domain-modeling` | The two halves of `grill-with-docs`. Use alone for a plain interview or a glossary edit. |
| `shaping-pisb` | Write the Problem, Impact, Solution and Benefit |
| `shaping-prfaq` | Write the press release and FAQ |
| `shaping-six-pager` | Write the narrative memo, section by section |
| `shaping-research` | Write a fact pack for one research question |
| `shaping-spine` | Agree the spine of a piece before the prose |
| `shaping-voice` | Rewrite text to the style guide and voice, and record preferences |
| `shaping-check` | Run the check and explain the gaps |
| `shaping-to-handoff` | Carry the outputs into the handoff kit |
| `to-questionnaire` | Turn questions only someone else can answer into a questionnaire |
| `wait-what` | Ask the agent to say its last message again, plainly |
| `wayfinder` | Plan an effort too big for one session as a map of decision tickets |
| `retro` | Review a session and improve the kit's rules, checks and skills |
| `writing-for-agents` | Write or edit a skill or this file |

Eight of these skills are copied from github.com/mattpocock/skills under the MIT License. See `THIRD_PARTY_NOTICES.md`.
