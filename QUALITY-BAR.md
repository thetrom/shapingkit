# Quality bar

This page says what "good enough to show a reader" means for shaping documents. The check script (`tools/shaping_check.py`) tests the parts a program can test. A person reads for the rest.

## Use it at any stage

- **Documents you are still writing** (`draft` or `needs-revision`) get every check. A gap shows as **TO DO** and does not fail the run.
- **Documents marked `ready`** are held to the full bar. A gap is an **ERROR** and fails the run. Only a person sets `ready`.
- **Warnings** are hints for a person. Style warnings in particular need judgement: a long sentence in a table of facts may be fine.

## What the check script tests

"Error or to do" means an error in a `ready` document, and a to-do item in a document still being written.

| Rule | Severity | What it checks |
| --- | --- | --- |
| M1 | error | `shaping/shaping.yaml` exists |
| M2 | to do | The manifest names the product and the kit version |
| M3 | error | Every manifest line is flat `key: value` |
| F1 | error | Every document except the glossary and decision records has front matter with id, title and a valid status (draft, ready, needs-revision) |
| F2 | error | A `ready` document has `reviewed_by` and `reviewed_on` |
| P1 | error or to do | Template placeholders `[Fill in ...]` are left |
| P2 | error or to do | The "Fictional example" section is still in the file |
| G1 | to do | The glossary has at least one term |
| G2 | error | A glossary term is defined twice |
| G3 | to do | A glossary term has no definition |
| G4 | warning | The glossary has no `Status:` line |
| G5 | warning | With `--terms`: a word from a glossary "Avoid" list is used in the PISB, PRFAQ or six-pager |
| A1 | error | A decision record is not named `NNNN-short-name.md` (to do: the template is still in `shaping/adr/`) |
| A2 | error | Two decision records share a number |
| A3 | error | A decision record does not start with `# <the decision>` |
| A4 | warning | A decision record has no status line, or its status is not proposed, accepted, rejected or superseded |
| A5 | warning | Decision numbers skip |
| I1 | error | The same EVD-### or FCT-### is used twice |
| E1 | error or to do | An evidence entry has no link (or "Derived"), no check date, no strength (Strong, OK, Weak) or no context |
| E2 | error or to do | A fact-pack entry has no web link, no source date, no claim or no strength |
| E3 | warning | An evidence entry was checked more than 180 days ago |
| R1 | error or to do | The PRFAQ or six-pager cites [n] with no entry under References |
| R2 | warning | A reference entry is never cited |
| R3 | error | A reference number is defined twice |
| R4 | warning | A reference entry has no link |
| S0 | warning | The style guide has no "Words the check flags" section |
| S1 | warning | A flagged word (hype, vague, or a word with a plainer swap) in the PISB, PRFAQ or six-pager |
| S2 | warning | An em dash |
| S3 | warning | A semicolon outside a table |
| S4 | warning | Sentences over 25 words, counted per document |
| S5 | warning | A contrast used for effect, such as "isn't just" or "not X, but Y" |

The style rules (S1 to S5) skip guidance lines (`>`), code blocks, headings, "Working notes", "References", "Appendix A" and "Fictional example". Change the flagged words in the style guide, under "Words the check flags".

## What a person checks

Before the PISB is ready:
- Does every Impact line describe the cost of the problem, not the product?
- Does every Benefit depend only on what the product controls?
- Would a reader who knows the field agree the Problem is real and common?

Before the PRFAQ is ready:
- Can the reader say what the product does after the headline and the subheading?
- Does the release read as a real release, with limits and technical detail in the FAQ?
- Does the internal FAQ answer the hardest question an investor or a leader would ask, and does an ADR back each answer?
- Are the fictional names and customers listed in "Working notes"?

Before the six-pager is ready:
- Can a reader who stops after the introduction state the decision asked for?
- Does each "we found no" claim have its search scope in Appendix B?
- Is every number the author has not set left as a blank?

At any time:
- Run the `shaping-reader` agent as the target reader. Fix where it stopped before you polish anything else.
