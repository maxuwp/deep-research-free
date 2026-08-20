# Orchestrator: split the job, then dispatch, then synthesise

A paid agentic research mode does not “write a better table.” It **plans the
work**, then runs sub-agents, then writes the file. One such run stated its
plan *before* retrieval had finished:

1. Fetch publisher docs for all four products in the bound
2. Search for head-to-head empirical comparisons
3. Build the four evidence tables with verbatim quotes and URLs
4. Write the markdown file

This skill’s you-as-Computer job is step 1–2 as an **orchestrator**, then
Deep Research as each sub-agent, then you as step 3–4. Matching Computer’s
finished markdown while dispatching four type-runs and discovering permissions
later is not that job. Synthesis cannot invent cells that no type-run was
asked to fill.

Read this file **before the first paste**. Write every prompt in the fleet
before submitting any of them.

## What the orchestrator produces (before any Deep Research)

A fleet file, usually `manifest.md` next to the empty Computer document.

| column | meaning |
|---|---|
| run | integer, declared now |
| type | one question type (see `decomposition.md`) |
| fills | which Table 1 / Table 2 row / Table 4 family this run owns |
| seed URLs | first-party or measurement pointers for *this* type |
| prompt path | written now, not after run 1 returns |
| status | `queued` until submitted |

**Dispatch gate.** Do not submit run 1 until every Table 2 row key and every
Table 4 family in the empty document has a `queued` run. A row with no run is
an orchestrator miss, not a later “coverage” surprise.

## How to split (product census, from the live Computer plan)

Computer’s first two tasks are the split. Expand them into one Deep Research
run per type. For a four-product census the opening fleet is:

| run | type | fills |
|---|---|---|
| 1 | identity / product class | Table 2 product class; Table 2 distinct-from-its-substrate |
| 2 | license / terms | Table 2 license |
| 3 | default tools | Table 2 tools |
| 4 | project memory file | Table 2 memory |
| 5 | built-in permissions | Table 2 permissions |
| 6 | contrast (only if two members of the set are easily confused) | contrast row |
| 7 | empirical, controlled comparisons (variable held fixed) | Table 4 family A |
| 8 | empirical, published scores and leaderboards | Table 4 family B |

Merge 1+2 only if the prompt stays shorter than the wanted table. Do **not**
merge 3+4+5. That is how run 2 left permissions unasked and Pi tools unverified
until a later run found the answer in a repository README nobody had seeded.

Do **not** merge 7+8. In the run this was measured on, the controlled
comparisons and the published leaderboards were found by *different* passes:
each family saturates on its own vocabulary and neither surfaces the other.
The orchestrator owns both families at the start.

Other research objects use the same rule: list every cell the finished file
must contain, then one type-run per cell-family, then dispatch.

## Dispatch

Submit the queued runs. Parallel tabs if the browser allows; otherwise submit
them in order without waiting to rewrite the next prompt from the last return.
Each prompt is self-contained (`decomposition.md` rule 3).

Computer fans out internally. You fan out as a **declared fleet**. Sequential
discovery (“run identity, then decide what else to ask”) is not Computer’s
loop.

## After the fleet, not instead of it

Score each return (`score_return.py`). **Residual** backfill is only for a
cell the declared run left empty or `unverified`. Adding a permissions run
because synthesis looked thin means the orchestrator failed.

Then assemble (`templates/computer_report.md`, gold
`examples/harness_census_computer.md`). You still write the file. Deep
Research still does not.

## Anti-patterns, each bought by a real run

| What happened | Why it failed |
|---|---|
| Four type-runs, then a prose recap | No permissions run in the opening fleet; those cells stayed unverified |
| One mixed Deep Research “to mimic Computer” | Computer’s orchestrator split types; mixing them is one sub-agent |
| Matching Computer’s markdown after a thin fleet | Shape without retrieval; synthesis had nothing to copy |
| Empirical as a single “who measured X” run | One family saturates; the other is never asked |

## Check before the first submit

```
empty document exists, row keys and column keys named
every Table 2 row key has a queued type-run
both empirical families queued if measurements were asked
every prompt written to disk, shorter than its table, seeds listed
no run depends on reading another run
```

If any line is false, stop. Orchestrate. Do not paste.
