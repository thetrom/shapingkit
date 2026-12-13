---
name: shaping-pisb
description: Draft or tighten the PISB (Problem, Impact, Solution, Benefit) in shaping/pisb.md from the glossary, the decisions and the evidence. Use after the first grilling rounds and before the PRFAQ, or when someone asks for the problem, the impact, the value or the benefits.
---

# Write the PISB

## Steps

1. Read `shaping/GLOSSARY.md`, `shaping/adr/`, `shaping/evidence.md`, `shaping/style-guide.md` and `shaping/voice.md`.
2. Draft one part at a time, in order: Problem, Impact, Solution, Benefit. Show each part and wait for the person before the next.
   - **Problem:** one routine and one failure, for one kind of customer. If the problem needs a story, agree its spine with `shaping-spine` first.
   - **Impact:** the cost of the problem today, one line per stakeholder, each with a number and an EVD-###. Impact describes the problem. Do not mention the product here.
   - **Solution:** numbered steps in glossary terms, each naming who does what. End with one plain scope sentence that says where the product stops. Check every step against the ADRs.
   - **Benefit:** what the customer gains from the solution. Promise only what the product controls. Leave out gains that depend on something outside it, and say so to the person.
3. When a line needs a fact that `evidence.md` does not have, do not write the number. Leave `[fact needed: ...]` and add the question to a list for `shaping-research`.
4. Run `python tools/shaping_check.py` on the file and fix what it flags.

## Stop and show the person

- The part you drafted.
- Facts still needed.
- Any place the draft contradicts an ADR or uses a term the glossary does not have. A new term goes back to `grill-with-docs`.
