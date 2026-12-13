---
id: STYLE
title: Style guide
status: draft
owner:
reviewed_by:
reviewed_on:
updated:
---

# Style guide

> **Purpose.** The rules every shaping document follows: the PISB, the PRFAQ, the six-pager and any pitch line. The rules adapt ASD-STE100 Simplified Technical English, Minto's pyramid and Amazon's working-backwards writing. Change the rules to fit your readers. Keep the "Words the check flags" section in its format, because `tools/shaping_check.py` reads it.
>
> Write who your readers are first. Executives, investors and heads of a department read differently from engineers. Many are not experts in your field.

## Readers

[Fill in: who reads these documents, what they know, and what they decide after reading.]

## Structure

1. **Answer first.** The first sentence states the offer or the conclusion.
2. **Pyramid.** Give the answer, then at most three supporting points, then the evidence.
3. **Work backwards.** Describe the customer and the result as if the product already exists.
4. **Size to the slot.** A 30-second pitch is about 75 words. A 5-minute pitch is about 650 words.

## Sentences

- Use active voice. Every sentence names who does what: "Scientists rerun experiments," not "Experiments get rerun."
- Write one idea per sentence. Use at most 20 words for an instruction or a claim, and 25 for a description.
- Use the common word: "use" not "leverage", "help" not "empower", "start" not "unlock".
- Give each term one meaning. Use the term from `GLOSSARY.md` every time.
- Put a number, a name or a source behind every claim. If there is no number, say what is unknown.
- Write numbers as digits with units. Write dates as YYYY-MM-DD in working files.
- Do not use em dashes, arrow chains or semicolons in reader-facing text.

## Patterns that make text sound machine-written

- Abstract things doing human actions: "results get lost", "data dies in files", "the team pays for it".
- "It's not X, it's Y" and "X isn't just A, it's B".
- Any contrast used for effect: "a catalog, not a copy", "X instead of Y". State what the thing does, in positive terms. Put scope limits in one plain scope sentence.
- Metaphors in place of facts, unless a fact follows in the same sentence.
- Triplets for rhythm ("faster, cheaper, better").
- Rhetorical questions and dramatic one-word sentences.
- Claims of certainty the evidence does not support. Label targets as targets and estimates as estimates in working files.

## Evidence

- Use only facts in `evidence.md`, or facts you check on a page you open, with its link. Use current sources. Never write a fact from memory alone.
- Label a source paid by a vendor as a vendor source, or leave it out of executive lines.
- Round an estimate honestly: "about $850M", not "$850M".
- Write a claim about competitors with its date and scope: "As of December 2026, we found no product that ..." Never write "nobody does this".

## Words the check flags

> `tools/shaping_check.py` reads the lines below. Keep the format `Name: word, word, word`. A line called `Swap` lists `word=better word` pairs. Add or remove words to fit your readers.

Hype: revolutionize, revolutionary, transform, transformative, unlock, game-changing, seamless, seamlessly, cutting-edge, robust, holistic, paradigm, world-class, best-in-class, synergy
Vague: user-friendly, scalable, easy, simple, fast, powerful
Swap: leverage=use, utilize=use, facilitate=help, initiate=start, empower=help, commence=start

## Self-check before handing back

- Read each sentence. Who is the subject, and what do they do? Rewrite any sentence with an abstract subject.
- Count the words in each sentence.
- Search the draft for every flagged word and pattern above. Run `python tools/shaping_check.py`.
- List any claim you could not support.
