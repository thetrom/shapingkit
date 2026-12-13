# Templates

`shaping-start` copies this folder into `shaping/` in a product repository. Each file has its purpose at the top, in lines that start with `>`. Delete those lines, and the "Fictional example" section, once the file has real content.

| File | Made by | Feeds |
| --- | --- | --- |
| `shaping.yaml` | `shaping-start` | Every skill |
| `style-guide.md` | The author, once | Every document |
| `voice.md` | Every session that hears a preference | Every document |
| `GLOSSARY.md` | `grill-with-docs` | Every document. Handoff kit B2. |
| `adr/` | `grill-with-docs` | PRFAQ internal FAQ, six-pager tenets and alternatives. Handoff kit B3. |
| `grilling-log.md` | `grill-with-docs` | The person's view of what moved |
| `evidence.md` | Every skill that uses a fact | Every document. Handoff kit evidence bank. |
| `research/` | `shaping-research`, in its own session | `evidence.md`. Handoff kit research (R). |
| `spines.md` | `shaping-spine` | PISB, PRFAQ, six-pager |
| `pisb.md` | `shaping-pisb` | PRFAQ, six-pager. Handoff kit A3. |
| `prfaq.md` | `shaping-prfaq` | Six-pager. Handoff kit PRFAQ. |
| `six-pager.md` | `shaping-six-pager` | The decision meeting. Handoff kit B1, C1, C2. |

The glossary and decision records have no front matter, so the handoff kit's import script and the upstream `domain-modeling` skill both read them as they are.
