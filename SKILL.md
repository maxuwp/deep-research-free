---
name: deep-research-free
description: Run deep research as an evidence pipeline, with or without a paid research subscription. Orchestrate first (write the empty report, declare the whole fleet of runs), then dispatch one question type per run, then synthesise and score. Works on a paid Deep Research mode or on ordinary web search; the fallback path is first-class. Never use a fast conversational search mode for verification. Use when a question needs published sources with verbatim quotes and resolvable URLs: verify what a source says, census what many institutions publish, settle a contested fact, audit citations. Triggers on "research this properly", "check this against the literature", "deep research", "find out what the sources actually say", "verify these citations", "census of published X". Not for quick lookups a single web search answers faster.
---

# Deep research, run as an evidence pipeline

## What this skill is for

Perplexity answers research questions well and cites sources badly. Left to its defaults it returns a
fluent report whose citations point at summaries of the sources rather than the sources, drops half
the population it was asked to cover, and delivers a partial export. All three failures are
recoverable, but only if the run is shaped as an evidence pipeline before it starts.

This skill is that shape. It was derived from four real runs against a live research problem, and
every rule in it was bought by a specific failure. The failures are recorded in
`reference/lessons.md` so the rules can be argued with rather than obeyed.

**The division of labour that works:** you orchestrate (split the finished file into type-runs and
write every prompt), Deep Research retrieves each type, you synthesise, and you personally verify
whatever a decision rests on. Computer’s first act is the plan. A thin fleet cannot be synthesised
into Computer’s report. Do not ask Deep Research to summarise or to recommend.

## The pipeline

1. **Frame the question as strands.** Four to seven, each independently answerable. A strand is a
   question type, not a topic. See `reference/decomposition.md`.
2. **Bound the population.** Say how many items, name them, and demand a roll call. Unbounded
   populations are where Perplexity satisfices: given 29 items it delivered 15 and said so honestly.
3. **Fix the pass bar in writing, before the run.** What counts as a satisfactory return, decided in
   advance so the judgement is not made after seeing the result.
4. **Record blind controls.** Two or three items whose answer you already know or strongly expect,
   placed in the run without being marked, with the expected finding written down somewhere the run
   cannot see. This is the only way to tell a good return from a fluent one.
5. **Choose the mode.** Default is a **Deep Research series** that reconstructs Computer’s
   research loop. A vendor's own agentic mode is optional, and only when the person you are
   working for asks for it. Never a fast conversational search mode for verification.
   **No subscription? `reference/direct_research_fallback.md` is the whole path, and nothing
   below changes except the retrieval tool.** Anatomy: `reference/computer_level_output.md`.
6. **Orchestrate before any paste.** Write the empty Computer document
   (`templates/computer_report.md`) with every Table 2 row key and every Table 4
   family named. Then write the **full fleet** in the manifest: one queued
   type-run per row key and per empirical family, every prompt on disk. See
   `reference/orchestrator.md`. Do not submit run 1 until the dispatch gate
   passes. Sequential discovery is not Computer’s plan.
7. **Build those prompts** from `reference/deep_research_prompts.md` (short
   question, shorter than the wanted table; first-party URLs seeded). Encode
   host class in the question. Do **not** ask Deep Research for a downloadable
   file. Official split: Deep Research researches; Computer (or you) writes
   the file.
8. **Dispatch the fleet.** Search menu → **Deep research**. Parallel tabs if
   possible. Verify the mode after any reload. Read each answer **off the page**.
   Do not rewrite the next prompt from the last return.
9. **Score the fleet** with `scripts/score_return.py`. Residual backfill only
   for cells a *declared* run left empty (`direct_research_fallback.md` if Pro
   is not authorised). A new type that the empty document already required is
   an orchestrator miss, not coverage.
10. **Assemble** from the fleet into `templates/computer_report.md` so the file
    matches `examples/harness_census_computer.md`. Union empirical families.
    Score with `scripts/score_computer_report.py`. A prose recap is not done.
11. **Verify the load-bearing claims yourself.** Anything a decision rests on
    gets opened and quoted by you, not by the run.

## The run contract, in one paragraph

Every Deep Research prompt carries three short blocks: output discipline (tables not essays, no
recommendations), evidence rules (verbatim quote plus the full URL of the page hosting those exact
words, a self-declared host class per row, and an honest `unverified` when either is missing), and
a roll call (rows, then host-class counts that sum to the row total). Delivery of a downloadable
markdown file is **not** part of a Deep Research prompt. The long four-block text in
`reference/run_contract.md` is for Computer or for a human who will export by hand; Block D is
omitted on Deep Research.

## The two rules that do the most work

**Host class, self-declared.** Perplexity's own documentation says source constraints belong in
retrieval parameters because prose filters "may not carry through every turn of the loop". Without API
access you cannot set the parameter, so stop trying to prevent the wrong host and force it to be
declared instead. Each row states whether its URL is the `publisher`, the `author`, an
`object-of-study`, a `rehost`, or a `secondary` source, and any rehost or secondary must carry the
canonical publisher URL in the same cell. A labelled rehost is repairable in one fetch. An unlabelled
one is invisible. This rule was added after a run cited a personal website for a book, a college
mirror for a standard, and a university page quoting an author instead of the author, with a rule
forbidding exactly that sitting in the prompt. On its first use under the new rule the return declared
all four of its own weak hosts.

**An honest `unverified` beats a plausible answer.** State it as the most important rule in the
prompt, and say that a negative finding is a successful answer provided the run says where it looked.
Runs given this permission return usable negatives: "no instrument reports inter-rater reliability,
here are the seven databases I searched". Runs not given it manufacture a citation.

## What this skill will not do

It will not tell you whether the answer is true. It gets you traceable sources, a declared confidence
about each one, and a mechanical check that the shape holds. Judging the substance is yours, and the
step where projects go wrong is treating a well-formed table as a verified one. `reference/synthesis.md`
carries the evidence-level scheme for keeping that distinction.

## Files

| File | Read it when |
|---|---|
| `reference/direct_research_fallback.md` | **you have no paid research mode** — the whole path |
| `examples/specimen_report_shape.md` | seeing the target shape. Fabricated on purpose; never cite it |
| `templates/computer_report.md` | starting the empty report, before any retrieval |
| `templates/fleet.md` | opening dispatch table; fill before the first paste |
| `reference/report_rubric.md` | judging the assembled report |
| `scripts/score_computer_report.py` | mechanical Computer-shape check |
| `reference/run_contract.md` | Computer or hand-export; omit Block D on Deep Research |
| `reference/prompt_template.md` | a same-type multi-strand run |
| `reference/orchestrator.md` | **before the first paste** — split, fleet table, dispatch gate |
| `reference/computer_level_output.md` | how Computer researches and the document shape |
| `reference/deep_research_prompts.md` | writing each queued prompt |
| `reference/modes.md` | Deep Research series vs Computer vs fallback |
| `reference/decomposition.md` | the question is large, or you are unsure how to split it |
| `reference/synthesis.md` | a return has arrived and you are writing it up |
| `reference/lessons.md` | you want to know why a rule exists, or you are tempted to drop one |
| `scripts/score_return.py` | a single type-run table |
