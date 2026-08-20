# [Title — Evidence Tables]

Bound: [named population, N items]. Date: [YYYY-MM-DD].
Method: Deep Research type-runs. Assembly matches a Perplexity Computer deliverable (see `examples/harness_census_computer.md`).

## Table 1 — Sources

| id | publisher | title | year | URL | host_class |
|---|---|---|---|---|---|
| S1 | | | | https:// | publisher |
| S2 | | | | https:// | publisher |

`host_class` is exactly one of: `publisher` | `author` | `object-of-study` | `rehost` | `secondary`. Compound labels (`publisher / object-of-study`) are not used. If `rehost` or `secondary`, put the canonical publisher URL in the same cell.

## Table 2 — Matrix

One mini-table per matrix **row key**. Do not flatten to a single token cell. Computer writes token, quote, URL, and host_class at every intersection; the series must too.

Legend: **specified** | **absent-by-design** | **not-addressed** | **unverified**.

### Row 1 — [item name]

| field | [col A] | [col B] | [col C] | [col D] |
|---|---|---|---|---|
| token | specified | specified | specified | specified |
| quote | "…" | "…" | "…" | "…" |
| URL | https:// | https:// | https:// | https:// |
| host_class | publisher | publisher | publisher | publisher |

Repeat this block for every row key (product class, license, tools, memory, permissions, …).

## Table 3 — Reconciliation

Denominator = N columns in Table 2.

| Table 2 row | distinct answers | n of N | verdict |
|---|---|---|---|
| | | of N | stable / contested / absent |

## Table 4 — Empirical

Omit only if the question had no measurement layer. Honest shortfall is a successful table. Keep **leaderboards and bake-offs**; one Computer pass will miss rows another retrieval found.

| finding | number | sample | verbatim sentence | URL | host_class | model held fixed? | verdict |
|---|---|---|---|---|---|---|---|
| | | | "…" | https:// | publisher | yes / no / partial / n/a | counted-and-reported |

## Where I looked (negatives)

For every `not-addressed` or `unverified` cell, name the URLs or databases searched. A negative without a search path is not done.

## Unverified items

| item | reason |
|---|---|
| | page blocked / no verbatim quote / host is secondary without canonical |

## Audit notes

- Matching rule:
- Companion type-run files:
- Coverage: empty matrix intersections = 0 before done.
