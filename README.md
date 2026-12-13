# Shaping kit

A template for shaping a product idea before anyone builds it. You start with an idea and an author who decides. You end with a glossary, decision records, a PISB (Problem, Impact, Solution, Benefit), a PRFAQ, a six-pager and an evidence bank in which every fact has a source. The kit works with GitHub Copilot in VS Code, the Copilot CLI and the Copilot cloud agent.

The outputs feed the [handoff kit](https://github.com/thetrom/handoffkit). The glossary and decisions become its Part B (Build spec). The PISB, PRFAQ and evidence bank become its Part A (Proof).

The kit gives you:

- **Templates** for each shaping document (`templates/`).
- **Skills** that run each step with the author (`.github/skills/`).
- **A check script** that tests the documents on every pull request (`tools/shaping_check.py`, `QUALITY-BAR.md`).
- **Rules for agents** (`AGENTS.md`). The main rule: the author decides, and agents draft.

## The flow

The steps follow the order the work happened when this kit was first used.

| Step | What happens | Skill | Output |
| --- | --- | --- | --- |
| 1. Grill with docs | An agent interviews the author in rounds of numbered questions, each with a recommended answer. Each settled term goes into the glossary and each hard-to-undo decision into a decision record, the moment it settles. | `grill-with-docs` | `GLOSSARY.md`, `adr/`, `grilling-log.md` |
| 2. PISB | The argument in four parts. Impact is what the problem costs today. Benefit is what the solution gains. | `shaping-pisb` | `pisb.md` |
| 3. PRFAQ | Amazon-style working backwards: the launch-day press release, then the customer and internal FAQ. | `shaping-prfaq` | `prfaq.md` |
| 4. Six-pager | The narrative memo for the decision meeting, built section by section. | `shaping-six-pager` | `six-pager.md` |
| Alongside | Research in its own session. Vetted facts go into fact packs, apart from the prose. | `shaping-research` | `research/`, `evidence.md` |
| Alongside | The style guide (rules), the voice (the author's preferences) and spines (the beats of each piece, agreed before the prose). | `shaping-voice`, `shaping-spine` | `style-guide.md`, `voice.md`, `spines.md` |

Grilling is the anchor. Every later document uses its terms and decisions. When a draft needs a term or a decision that does not exist yet, go back and grill that one question.

## How to use it with the GitHub Copilot app

You need the [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app), a Copilot plan, and Git.

1. **Make a repository for your product.** On GitHub, open this repository and click **Use this template**, then **Create a new repository**. Make it private if your notes are private. (A fork of a public repository must stay public. A template copy can be private.)
2. **Add it to the Copilot app.** In the sidebar, click the add icon next to **Sessions**, choose **Add GitHub repository**, and pick your new repository.
3. **Start a session** in **Interactive** mode in that repository.
4. **Check that the skills loaded.** Click **Customize**, then **Skills**, and look for the `shaping-` skills and `grill-with-docs`. Type `/skills reload` if they are missing.
5. **Set up.** Ask: "Use the shaping-start skill for <product>." Answer its short list of questions.
6. **Grill the idea.** Type `/grill-with-docs` and describe the idea. Answer each round. Read `shaping/GLOSSARY.md` and `shaping/adr/` as they grow.
7. **Write the documents in order.** `/shaping-pisb`, then `/shaping-prfaq`, then `/shaping-six-pager`. Each one works one section at a time and waits for you.
8. **Research in a separate session.** Start a new session and ask: "Use the shaping-research skill: <question>." The writing session then reads only the fact pack.
9. **Check.** Ask: "Use the shaping-check skill." Or run `python tools/shaping_check.py` yourself.
10. **Read it cold.** Type `/agent`, pick `shaping-reader`, and name the document and the reader.
11. **Keep the changes.** Click **Changes**, then **Create PR**. Read each document before you merge it.

**In VS Code or the Copilot CLI** the same files work. Open the repository folder, open Copilot Chat in agent mode (or run `copilot` in the folder), and type `/grill-with-docs`. Skills show up as slash commands.

You can do all of this without an AI tool. The templates, the quality bar and the check script work on their own.

## When shaping is done

Run `/shaping-to-handoff`. It maps each shaping file to a handoff record, runs the handoff kit's import for the glossary and decisions, and drafts the value claims from the PISB.

| Shaping | Handoff kit |
| --- | --- |
| `GLOSSARY.md` | B2 Glossary (imported) |
| `adr/` | B3 Decisions (imported) |
| `evidence.md` | Evidence bank (same IDs and fields) |
| `research/` | R Research (as sources) |
| `pisb.md` | A3 Value proposition (claims as hypotheses) |
| `prfaq.md` | PRFAQ |
| `six-pager.md` | B1 Scope, C1 Open questions, C2 Risks |

## Skills from Matt Pocock's repository

Eight skills come from [github.com/mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock, under the MIT License. The kit **copies** them rather than forking the repository:

- The MIT License allows copying and changing the files, as long as the copyright notice and the license text go with them. Each copied skill has a credit line at its top and its own `LICENSE.txt`. `THIRD_PARTY_NOTICES.md` lists every file and the upstream commit.
- A fork would bring all of the upstream repository, about 40 skills, and would stay tied to it. This kit needs 8 skills, changed for Copilot and for shaping.
- The cost of copying: upstream changes do not arrive on their own. `THIRD_PARTY_NOTICES.md` says how to update a copied skill.

| Skill | Why it is here |
| --- | --- |
| `grill-with-docs` | The anchor. It joins `grilling` and `domain-modeling`. |
| `grilling` | The interview in rounds, with a recommended answer for each question. |
| `domain-modeling` | Writes the glossary and decision records as answers settle. |
| `retro` | Reviews a session and turns repeated fixes into rules, checks or skills. This kit adds checks for writing sessions. |
| `wayfinder` | Plans an effort too big for one session as a map of decision tickets in GitHub Issues. Useful when shaping spans weeks. |
| `to-questionnaire` | Turns questions only a customer or an expert can answer into a questionnaire. |
| `wait-what` | Asks the agent to say its last message again in plain words and glossary terms. |
| `writing-for-agents` | `retro` needs it. It also guides edits to skills and `AGENTS.md`. |

Left out on purpose: the coding skills (`tdd`, `implement`, `to-spec`, `to-tickets` and others) belong after the handoff, with the build team. The upstream `research` skill is replaced by `shaping-research`, which adds strength marks and keeps facts apart from prose. The writing skills `writing-fragments`, `writing-shape` and `writing-beats` fit the six-pager well, but upstream marks them as in progress and may change them. Add them once they are stable.

The kit's own changes to each copied skill: links to other skills by file path instead of a tool call, the Copilot file names for steering files, and an "In this kit" section with the paths and lessons for shaping.

## Fictional example

Every template ends with a short "Fictional example" about Kettle, a made-up app that suggests a café's milk order. Delete the example once the document has real content.
