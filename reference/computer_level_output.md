# Computer-level results, produced with Deep Research

This file is the bar. A Deep Research series is finished only when the **local
synthesis file** matches this object. Thin type-run tables plus a prose recap
are not Computer-level.

## How Perplexity Computer actually researches

From Perplexity’s own pages (not inference):

| Source | What Computer does |
|---|---|
| Help Center, “What is Computer?” | “Perplexity answers your questions. Computer does your work.” Search synthesises information; Computer writes the document. |
| Introducing Perplexity Computer (2026-02-25) | Describe an **outcome**. Computer breaks it into **tasks and subtasks**, creates **sub-agents** (web research, document generation, data processing). Coordination is automatic. |
| Deep Research, now in Computer (2026-06-11) | Deep Research **plans**, runs **multiple searches**, reads, decides the next search, **checks whether it has enough evidence**, **notes conflicts**, then synthesises **one** answer. Before that date, users ran Deep Research in one thread and opened Computer in another to make the deliverable. |
| Search as Code (research.perplexity.ai, 2026-06-01) | Inside Computer, a task may run **hundreds or thousands of retrievals**. The model writes code that (1) encodes the **source-class rule in the query** (e.g. vendor-owned pages only), (2) **fans out**, (3) computes a **coverage** summary and **backfills** sparse cells, (4) **extracts** against a schema (quote, URL, severity, confidence), (5) **rejects aggregators**. |

Computer’s research loop, named:

1. **Outcome** — the finished document, not a chat answer.
2. **Decompose** — one subtask = one question type.
3. **Source-class in the query** — publisher/author first; aggregators out.
4. **Fan-out** — parallel retrieval per subtask / per item.
5. **Coverage** — count filled cells; backfill empties; do not declare done with holes.
6. **Verify** — verbatim quote + hosting URL + host class; conflicts kept.
7. **Deliver** — one titled markdown (or PDF) with the tables below.

Standalone Deep Research still **does not** write that file well if you ask it
to. Official product split: Deep Research researches; Computer (or **you**)
writes the deliverable. This skill uses **you as orchestrator** for steps 1–2
(`reference/orchestrator.md`), Deep Research for steps 3–5 (one type-run per
sub-agent, all declared before the first submit), and **you** for steps 6–7.

## The deliverable shape

The bar was set by four real fan-out reports measured while this method was being
built. They ran **15 to 35 KB**, and every one of them had the same anatomy:
`host_class` on every source, a stacked matrix carrying token, quote, URL and host
class at each intersection, model-held-fixed on the empirical rows, a search path
for every negative, and an Unverified items table.

Those reports contain a research organisation's own material and are not
distributed here. What ships instead is
`examples/specimen_report_shape.md`, a **fabricated** report of exactly that shape,
labelled as fabricated on its first line so no model can lift a row out of it as
evidence. Use it to see the target and to test the scorer, never to cite.

Empty shell: `templates/computer_report.md`. Rubric: `reference/report_rubric.md`.

Required tables in the synthesis file:

1. **Sources (S1…)** — publisher, title, year, full `https://` URL, **host_class**.
   Countable census (live Computer harness file: 23 source rows).
2. **Matrix** — one mini-table per row key. Every intersection has a closed
   token **and** a verbatim quote **and** the hosting URL **and** host_class.
   A single token cell is not Computer-level. Empty intersections fail.
3. **Reconciliation** — distinct answers per Table 2 row, n of N, `stable` /
   `contested` / `absent`.
4. **Empirical** — number, sample, verbatim sentence, URL, host_class,
   **whether the model was held fixed**, verdict. Union leaderboards *and*
   bake-offs; do not drop one family because the other was found.
5. **Where I looked** — search path for every negative.
6. **Unverified items** — page blocked, quote missing, secondary host.
7. **Audit notes** — matching rules, companion files named and present.

A Computer specimen is 15–35 KB of those tables. A 3 KB “what we learned”
note is not this object. Do not write an introduction; Computer still did,
and those notes belong under Audit / Unverified, not above Table 1.

## Playbook: Deep Research series that reaches this bar

Write the **empty Computer document** first (every row key, every empirical
family). Then write the **fleet of prompts**. Then submit. Then fill the
document. See `orchestrator.md`.

| Computer step | This skill |
|---|---|
| Outcome | Path of the synthesis `.md` with empty Table 1–4 shells |
| Decompose | Orchestrator: one queued Deep Research run per Table 2 row key and per Table 4 family. All prompts on disk before submit. Never one mixed mega-prompt. |
| Source-class in the query | Seed first-party URLs; host class required; aggregators are pointers |
| Fan-out | Dispatch the **declared fleet** (parallel tabs if possible). Do not invent the next type from the last return. |
| Coverage | Residual only: a cell a declared run left empty. A missing type is an orchestrator miss. |
| Verify | `score_return.py` then you. Conflicts stay in Table 3. |
| Deliver | **You** assemble Tables 1–4. Do not ask Deep Research for “one markdown file for download.” |

### Coverage gate (must run)

Before calling the series done:

```
empty_cells = matrix cells that are blank or missing
if empty_cells: run a backfill Deep Research on those cells only
if Table 1 has fewer publishers than the bound: another census run
if empirical asked and counted-and-reported < target: record shortfall in Table 4, do not invent rows
```

Stop only when a reader can, from the synthesis file **alone**, list every
source with a URL, see every matrix cell filled, see a counted reconciliation,
and see measured numbers where asked.

## Official URLs (for the skill author, not for pasting into a user prompt)

- https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer.html
- https://www.perplexity.ai/hub/blog/introducing-perplexity-computer
- https://www.perplexity.ai/hub/blog/deep-research-now-in-computer
- https://research.perplexity.ai/articles/rethinking-search-as-code-generation
- https://www.perplexity.ai/hub/products/deep-research
