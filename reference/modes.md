# Choosing the mode

## Default: Deep Research series, not Computer

Perplexity’s Help Center: “Perplexity answers your questions. Computer does your work.”
Computer (2026-02-25) breaks an **outcome** into tasks and sub-agents. Deep Research inside
Computer (2026-06-11) plans, searches repeatedly, checks coverage, notes conflicts, then
writes **one** answer. Search as Code (2026-06-01) is how Computer retrieval actually runs:
source-class in the query, fan-out, coverage backfill, schema extract, aggregator reject.

This skill’s substitute, **outside** Computer: **you** are the orchestrator
(Computer’s plan), Deep Research is each sub-agent, **you** write the document.
See `orchestrator.md` and `computer_level_output.md`.

1. Split the finished file into a **fleet** (every Table 2 row key, both empirical
   families). Write every prompt before the first submit. See `orchestrator.md`.
2. Dispatch those Deep Research runs. Each has one type, a bounded population,
   and the run contract. See `decomposition.md` rule 1.
3. Score the fleet, residual-backfill only, then synthesise. Reconciliation is
   not a Perplexity strand.

A single Deep Research prompt that mixes types does **not** mimic Computer. That is the failure
rule 1 already recorded: the run picks one type and reports the others as unreached.

In the August 2026 composer the control is **Search → Deep research**. Do not press Computer unless
you have explicitly chosen the agentic mode for that run.

Deep Research writes a **report**. Prompt it as a research question
(`reference/deep_research_prompts.md`). Do not ask it to emit a downloadable
markdown file; that request produced a stub artifact that restated the query.

| Mode | Cost observed | Use it for | Its failure mode |
|---|---|---|---|
| **Deep Research series** (default) | one monthly Research query **per type-run** | any job that would otherwise be a Computer census-plus-matrix-plus-empirical: one type per run, you reconcile | same as a single Deep Research: ignores prose source-tier rules unless host-class is declared |
| **Computer** | ~300 credits per run | optional, only when you want the vendor to fan out one mixed job internally | none observed on either run when the contract was applied; still not the default |
| **Deep Research** (single run) | one monthly Research query | a bounded question of **one** type, four to seven strands, countable target | ignores prose source-tier rules; will cite a real document on the wrong host unless the host-class rule forces a declaration; **drops a second type** if you mix |
| **Pro Search** | one of a large daily allowance | locating candidate primary sources fast | **not usable for verification.** See below |
| **Direct retrieval by you** | nothing | verifying anything a decision rests on | slow per item, so reserve it for load-bearing claims |
| **Direct-retrieval fallback** | nothing extra | Pro / Deep Research / Computer not authorised. Same Computer document, same rubric. See `direct_research_fallback.md` | thinner source set; must label the method; must not pretend it was Deep Research |

Measured on a live research problem, 2026-07-31 to 2026-08-01, on a Perplexity Pro subscription.
Costs are what that account was charged; treat them as an order of magnitude, not a price list.

## Why Pro Search cannot verify

Four single-anchor Pro Search queries were run with the full contract compressed into one paragraph.
The format held every time. **Zero of four cited the original publication**, in queries that excluded
teaching-centre, course and blog pages by name. Two verdicts were wrong in ways that mattered: for
Bloom's revised taxonomy it quoted a university teaching-centre tip sheet saying learners "progress in
a linear manner", which the revised taxonomy's own text contradicts; for Mayer's personalization
principle it returned a verdict pointing the wrong direction from a university-hosted copy of the
book, without the operationalization the query asked for directly.

The diagnosis is structural, not a prompting problem. Pro Search answers fast from readily indexed
pages, and for well-known frameworks the readily indexed pages are teaching-centre summaries, which
are exactly the population most likely to carry the popular simplification that the primary source was
written to correct. Deep Research is incomplete and honest; Pro Search is complete and confidently
wrong.

Pro Search is genuinely good at one job: finding where a primary source lives, in seconds. Use it as a
locator and read the document yourself.

## Deep Research: what changed and what did not

An early unbounded run reached 15 of 29 items and declared the other 14 unreached, correctly. Bounding
the population fixed that completely: a later four-strand run with a countable target reached four of
four with no silent omission. **Coverage is fixed by bounding the population.**

What bounding did not fix was source tier. The same run cited a personal website for a book, a college
mirror for a standards guide, and a secondary page quoting an author, with the prose rule against all
three sitting in the prompt. That is the failure the host-class rule now surfaces rather than prevents.

## Computer mode

Perplexity's own published account of Computer says it "will break it down into subtasks routed across
20+ frontier models" and runs multiple paths in parallel before reconciling them. The underlying
architecture, which they call Search as Code, generates code that fans out retrieval and then applies
deterministic filters, including rejecting aggregator URLs by a host predicate and computing a coverage
metric to backfill sparse cells before finishing.

Two consequences. First, an external orchestrator should give Computer the kind of work its internal
one is built for: name the strands, say they should be worked in parallel and reconciled at the end.
Second, some of what it does well cannot be reproduced in a cheaper mode by better prompting, because
it happens in code inside the run.

## The cost discipline that actually mattered

Both Computer runs cost about 300 credits, far less than budgeted, and the reason is worth keeping:
they were asked to **retrieve only**. Analysis, reconciliation and recommendation were done outside.
Asking the expensive mode to summarise and advise is where the money goes, and its summaries are worth
less than its retrieval.

## Running it yourself from a browser session

If you can drive the user's logged-in Perplexity session, do. Reading the answer off the page removed
every delivery defect at once: no CSV truncation, no bare hostnames, no companion file referenced but
never delivered. Those three defects cost more manual work across three runs than any substantive
error did.

Practical notes for driving the composer, which is a contenteditable rather than a textarea:

- `form_input` fails on it. Setting `value` does nothing.
- `execCommand('insertText')` works but flattens newlines, and does not reliably clear an existing
  draft first.
- Dispatching a `paste` ClipboardEvent with a `DataTransfer` carrying `text/plain` preserves line
  structure exactly. This is the reliable method.
- It appends rather than replaces, so clear the composer first with a real `cmd+a` keystroke followed
  by `Backspace`. A synthetic Range selection is not honoured.
- The draft survives a page reload, and the mode selector resets to Search. Set the mode after
  clearing, and verify it before submitting.
