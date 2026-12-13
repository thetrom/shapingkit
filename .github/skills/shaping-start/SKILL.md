---
name: shaping-start
description: Set up the shaping folder in a product repository from the kit templates and fill in the manifest. Use when someone starts shaping a new product or idea, or asks to set up the shaping folder.
argument-hint: "[product name]"
---

# Start shaping a product

Use this in a product repository made from the kit. In the kit repository itself, `shaping/` stays empty.

## Steps

1. Check that `shaping/shaping.yaml` does not exist yet. If it does, stop and suggest `shaping-check` instead.
2. Ask the person these questions in **one short list**, with a proposed answer for each where the repository or the person's notes suggest one:
   - The working name of the product or idea.
   - Who decides (the author)? Agents draft for this person.
   - Who reads the documents, and what do they decide after reading?
   - The author's position, if it matters: for example a solo founder, or a team inside a large company.
   - Is there an existing style guide, glossary, decision notes or research to bring in? Where?
3. Copy everything in `templates/` into `shaping/`. Keep the folder layout. Do not copy `templates/README.md`.
4. In each copied file, delete the `## Fictional example` section and everything under it. Delete `shaping/adr/0000-template.md` and keep a copy of its format in mind for the first decision.
5. Fill in `shaping/shaping.yaml` from step 2. Set `kit_version` to the newest version in `CHANGELOG.md` and `kit_copied_on` to today's date (YYYY-MM-DD).
6. Write the readers into `shaping/style-guide.md` under "Readers". Write the author's position into `shaping/voice.md`.
7. If the person has existing material, bring it in without changing its meaning:
   - A glossary: rewrite it into the format in `.github/skills/domain-modeling/GLOSSARY-FORMAT.md`.
   - Decision notes: one file per decision in `shaping/adr/`, numbered in the order they were made, each with a status line.
   - Verified facts: entries in `shaping/evidence.md`. A fact with no link or no check date stays out until someone checks it.
   - A style guide: merge its rules into `shaping/style-guide.md` and keep the "Words the check flags" format.
8. Run `python tools/shaping_check.py` and show the result. Every file starts as `draft`, so gaps show as TO DO and the run passes.

## Stop and show the person

- The files created.
- The check's table.
- The next step: run `grill-with-docs` on the idea. It builds the glossary and the first decisions, and every later document depends on them.
