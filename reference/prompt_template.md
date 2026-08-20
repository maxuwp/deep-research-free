# Prompt template

For **Deep Research**, prefer the short form in `deep_research_prompts.md`. The long form
below is for a type-run that still needs several same-type strands. Never paste the
delivery block ("one Markdown file") into Deep Research.

Fill in the bracketed parts, delete the guidance in italics, paste the whole thing. Nothing else in
the prompt, and never a file path.

---

Build an evidence table, not a report. This task has [N] independent strands. Do not write an
introduction, a discussion section, or a conclusion, and do not recommend anything. Begin with
Strand 1. A compact set of filled tables is a complete success; a long essay is a failure even if
everything in it is true.

THE QUESTION
[Two or three sentences. What you need to know and why the usual answer is not good enough. Name the
thing under test, and say plainly that any claim of yours quoted below is the hypothesis, not
context to reason from.]

STRAND 1 - [name it: what real X contain / the primary source / the census]
[The question. What a complete answer contains. The verdict token set, "with nothing appended". If a
negative is a legitimate answer, say so explicitly here: "A finding of not-addressed is a successful
answer to this strand, not a failure, provided you say where you looked."]

STRAND 2 - [name it]
[If this is a census: "Find at least [six] independently published [X], different publishers, no two
from the same institution." Then the table columns, pipe separated.]

STRAND 3 - [name it]

STRAND 4 - [name it. Last strand of THIS type-run only. Do not ask this run to reconcile a fleet
of other Deep Research runs; that synthesis is yours after scoring.]

EVIDENCE RULES
[Paste Block B from run_contract.md verbatim.]

[If the source tier differs by strand, add: "Source tier differs by strand, deliberately. For
Strands 1 and 3, only the author's own published work or its publisher counts; a summary is a
pointer. For Strand 2, an institutional page IS the object of study and is therefore a valid
source."]

CLOSE WITH THIS CHECK, AND WRITE NOTHING AFTER IT
[Paste Block C from run_contract.md verbatim, filling in the strand count and any census target.]

HOW TO DELIVER THE RESULT
[Paste Block D from run_contract.md verbatim. Omit if you are driving the browser and will read the
answer off the page.]

---

## Before you send it

- [ ] Strand count in the opening line matches the number of strands.
- [ ] Every strand has a closed verdict token set.
- [ ] Any census strand has a number in it.
- [ ] Negatives are explicitly permitted where they are a real possible answer.
- [ ] Blind controls are seeded in the item lists and recorded **outside** the prompt.
- [ ] The pass bar is written down.
- [ ] Mode is **Deep research** (Search menu), verified after any page reload, unless the
      you explicitly chose the agentic mode for this one run.
- [ ] This prompt is one question type. A second type is a second run.
- [ ] The prompt is shorter than the table you want back.
- [ ] No Block D / “offer a markdown file for download” on Deep Research.
- [ ] No file paths anywhere in the text.
