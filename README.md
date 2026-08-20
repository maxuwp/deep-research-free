# deep-research-free

A Claude skill for running rigorous, citation-traceable research and turning the return into a
report whose every claim can be checked — **with or without a paid research subscription**.

The expensive "deep research" modes are not valuable because they write better prose. They are
valuable because they *plan the fan-out before they retrieve*: they split an outcome into subtasks,
run each one separately, check coverage, and only then write one document. That plan is the part
you can do yourself. Once you are doing it, the retrieval underneath can be a paid Deep Research
mode, a plain web search tool, or a browser and your own patience. The output shape, the evidence
rules and the scoring do not change.

So this skill is two things: an **orchestration method** that reconstructs the fan-out, and a
**contract** that makes a return checkable instead of merely fluent. It costs nothing to run in its
fallback mode.

Every rule in it was bought by a specific failure across real runs. The failures are in
`reference/lessons.md` so the rules can be argued with rather than obeyed.

## Install

```bash
git clone https://github.com/maxuwp/deep-research-free.git
ln -s "$(pwd)/deep-research-free" ~/.claude/skills/deep-research-free
```

Then ask Claude to research something properly, or invoke the skill by name.

## The method in six lines

1. Write the **empty report first** — every table, every row key, every column, all blank.
2. Declare the **whole fleet** of runs before the first one: one question type per run, and one
   queued run for every row key the empty report contains.
3. Dispatch them. Paid Deep Research if you have it, ordinary retrieval if you do not.
4. Score each return **mechanically** before reading it for content.
5. Assemble into the empty report. Score the assembled document.
6. Open, by hand, whatever a decision actually rests on.

Step 2 is the one people skip, and skipping it is unrecoverable. Synthesis cannot fill a cell that
no run was ever asked to fill.

## Running it without a subscription

`reference/direct_research_fallback.md` is the whole path: the same empty report, the same evidence
rules, the same scorers, with ordinary web search and page fetches in place of a research mode. It
is slower and the source set is thinner, and the file must say so on its method line. What it does
not do is drop the standard of evidence, which is the part that mattered.

## What is in it

| Path | What it holds |
|---|---|
| `SKILL.md` | the pipeline, and the two rules that do the most work |
| `reference/orchestrator.md` | **read before the first query** — split, fleet table, dispatch gate |
| `reference/direct_research_fallback.md` | the no-subscription path, start to finish |
| `reference/decomposition.md` | how to split a question into strands, and how to seed blind controls |
| `reference/run_contract.md` | the blocks you paste into a prompt, verbatim |
| `reference/prompt_template.md` | fill-in template, with a pre-send checklist |
| `reference/deep_research_prompts.md` | the short form, for a research mode that writes a report |
| `reference/computer_level_output.md` | the anatomy of a finished report |
| `reference/report_rubric.md` | rubric for the assembled report |
| `reference/modes.md` | which retrieval mode to use, with measured costs and failure modes |
| `reference/synthesis.md` | the synthesis contract and the evidence-level scheme |
| `reference/lessons.md` | why each rule exists |
| `templates/computer_report.md` | the empty report, written before any retrieval |
| `templates/fleet.md` | the dispatch table, filled before the first query |
| `examples/specimen_report_shape.md` | a **fabricated** report of the target shape, labelled as such |
| `scripts/score_return.py` | mechanical check on one type-run's table |
| `scripts/score_computer_report.py` | mechanical check on the assembled report |
| `tests/` | regression guard for the coverage check; run after touching either scorer |

## The two rules that do the most work

**A row declares the class of its own host.** Not "cite good sources", which no research mode
reliably obeys, but: every row states whether its URL is the `publisher`, the `author`, the
`object-of-study`, a `rehost` or a `secondary` source — and a rehost or secondary carries the
canonical publisher URL beside it. Prose rules asking a model to avoid bad hosts are interpreted
turn by turn and quietly lapse. A declaration cannot lapse; it can only be wrong in a way you can
see and repair.

**Bound the population and demand a roll call.** "At least eight independently published examples,
no two from the same institution" is a target that can be missed *visibly*. "Survey the literature"
is not. Ask for rows per strand, then the sum, then the host-class distribution summing to the row
total. A run given 29 items once returned 15 and did not mention the other 14 until it was made to
count.

## Scoring

```bash
python3 scripts/score_return.py RETURN.md --expect-rows 22 --strands 4
python3 scripts/score_computer_report.py REPORT.md
python3 tests/test_score_computer_report.py
```

Hard failures are unambiguous whatever the table shapes: denied hosts standing as a row's sole
citation, citation mismatches, bare hostnames used as citations, a rehost or secondary row with no
canonical URL beside it, an empty cell in the matrix, and a row shortfall. Everything else prints
as a signal to read by eye.

Neither scorer checks whether a quoted sentence actually appears at the reported URL. That needs a
fetch, and it is the step worth your own effort.

## A note on the specimen

`examples/specimen_report_shape.md` is fabricated on purpose and says so on its first line. Its
sources do not exist and its URLs resolve to nothing. It is there so you can see the target and so
the scorers have something to score. The real reports this method was measured against contain
another party's material and are not distributed here.

## Licence

MIT. See `LICENSE`.
