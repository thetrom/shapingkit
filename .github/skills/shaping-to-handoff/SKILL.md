---
name: shaping-to-handoff
description: Carry the shaping outputs into a handoff package made with the handoff kit (github.com/thetrom/handoffkit), Part A and Part B. Use when shaping is done and someone starts the handoff, or asks how the shaping files map to the handoff.
---

# Carry shaping into the handoff

The handoff kit lives in its own repository. A product repository can hold both folders: `shaping/` from this kit and `handoff/` from the handoff kit. Copy the handoff kit's `templates/`, `tools/`, `AGENTS.md` and `.github/skills/handoff-*` into the product repository, then run its `handoff-start` skill. Move nothing by hand that the handoff kit's import script can bring in.

## The map

| Shaping file | Handoff record | How |
| --- | --- | --- |
| `shaping/GLOSSARY.md` | B2 Glossary | `python tools/handoff_import.py glossary shaping/GLOSSARY.md` |
| `shaping/adr/` | B3 Decisions | `python tools/handoff_import.py adr shaping/adr/` |
| `shaping/evidence.md` | Evidence bank | Copy the EVD-### entries. The IDs and fields match. The handoff kit ignores the extra `Strength` field. |
| `shaping/research/` | R Research | List each fact pack as a source (SRC-###) and run the handoff kit's `handoff-research` skill. A person confirms each finding. |
| `shaping/pisb.md` | A3 Value proposition | Each Impact line and each Benefit becomes a claim (CLM-###) with status `hypothesis`, citing its EVD-###. The Solution's scope sentence goes into A3's bounded scope. |
| `shaping/prfaq.md` | PRFAQ | Copy the release and the FAQ. Keep "Working notes" out. |
| `shaping/six-pager.md` | B1 Scope, C1 Open questions, C2 Risks | Tenets and the proposal inform B1. Each risk becomes an RSK-###. Each open question becomes a Q-### with a proposed default. |
| `shaping/style-guide.md`, `shaping/voice.md`, `shaping/spines.md` | None | These shape pitch writing. The handoff kit has its own style guide for build records. |

## Steps

1. Check that `handoff/manifest.yaml` exists. If not, tell the person to run the handoff kit's `handoff-start` first.
2. Run the two import commands. Show the table of missing fields the import prints.
3. Copy the evidence entries and the PRFAQ. Draft the A3 claims from the PISB. Write one record at a time and stop after each, as the handoff kit's rules say.
4. Run `python tools/handoff_check.py` and show the progress table.

Never set a handoff record to `ready`. A person does that.
