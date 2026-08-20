# SPECIMEN — Evidence Tables (shape only)

> **Read this first.** Every row below is **fabricated** to demonstrate the shape of a finished
> report. The sources do not exist, the quotes were written for this file, and the `example.org`
> URLs resolve to nothing. Do not cite anything here, and do not let a model copy a row out of it
> as if it were evidence. It exists so that `scripts/score_computer_report.py` has something to
> score and so that you can see the target before you build one.
>
> A real report of this shape runs 15–35 KB, because the quotes are real sentences from real pages.

Bound: four named systems, W, X, Y, Z. Date: 2026-08-19.
Method: five type-runs plus assembly. Substitute your own method line, honestly.

## Table 1 — Sources

Every source the report rests on, numbered, so a matrix cell can point at one. `host_class` is
exactly one of `publisher`, `author`, `object-of-study`, `rehost`, `secondary`. A `rehost` or
`secondary` row carries the canonical publisher URL beside it in the same row, which is what makes
a weak host a declared, repairable weakness rather than an invisible one.

| id | publisher | title | year | URL | host_class |
|---|---|---|---|---|---|
| S1 | Widget W Project | W documentation, configuration | 2026 | https://example.org/w/docs/configuration | publisher |
| S2 | Widget W Project | W licence file | 2026 | https://example.org/w/LICENSE | publisher |
| S3 | Widget X Inc | X reference, permissions model | 2026 | https://example.org/x/reference/permissions | publisher |
| S4 | Widget X Inc | X terms of service | 2025 | https://example.org/x/legal/terms | publisher |
| S5 | Widget Y Foundation | Y handbook, memory and state | 2026 | https://example.org/y/handbook/state | publisher |
| S6 | Widget Z Collective | Z README, default tool set | 2026 | https://example.org/z/readme | object-of-study |
| S7 | Third-party mirror of S6 | Z README, mirrored copy | 2026 | https://mirror.example.org/z/readme (canonical: https://example.org/z/readme) | rehost |
| S8 | Trade press | Comparison article naming all four | 2026 | https://press.example.org/four-widgets (publisher page: https://example.org/w/docs/configuration) | secondary |

## Table 2 — Matrix

One mini-table per row key, transposed, which is the shape a fan-out research mode produces: at
every intersection a verdict token, the sentence that earns it, the URL hosting that sentence, and
the class of that host. A single token cell with no quote beside it is not this table.

Legend: `specified` | `specified-minimal` | `absent-by-design` | `not-addressed` | `unverified`.

### Row 1 — licence

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | specified | specified | specified |
| quote | "W is distributed under a permissive licence with attribution required." | "Use of X is governed by these terms and not by an open-source licence." | "Y is released under a reciprocal licence; derivative works carry the same terms." | "Z is released into the public domain by its authors." |
| URL | https://example.org/w/LICENSE | https://example.org/x/legal/terms | https://example.org/y/handbook/state | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

### Row 2 — default tool set

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | specified-minimal | not-addressed | specified |
| quote | "By default W exposes read, write, and shell tools to the model." | "X exposes a single retrieval tool unless extensions are enabled." | "No page in the Y handbook enumerates a default tool set." | "By default Z gives the model four tools: read, write, edit, and run." |
| URL | https://example.org/w/docs/configuration | https://example.org/x/reference/permissions | https://example.org/y/handbook/state | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

### Row 3 — project memory file

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | not-addressed | specified | absent-by-design |
| quote | "W reads a project file at the repository root on every session start." | "The X reference does not describe a per-project memory file." | "Y stores project state in a versioned state directory." | "Z is stateless between runs by design; there is no memory file." |
| URL | https://example.org/w/docs/configuration | https://example.org/x/reference/permissions | https://example.org/y/handbook/state | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

### Row 4 — built-in permissions

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | specified | specified-minimal | unverified |
| quote | "Every tool call is checked against an allow list before it runs." | "X requires explicit consent for any action that leaves the sandbox." | "Y asks once per session and remembers the answer." | "No Z page located states a permissions model; see the search path below." |
| URL | https://example.org/w/docs/configuration | https://example.org/x/reference/permissions | https://example.org/y/handbook/state | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

### Row 5 — distinct from the underlying model

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | specified | specified | specified |
| quote | "W is a harness; it runs whichever model you configure." | "X ships with a default model and permits substitution." | "Y is model-agnostic and has no default." | "Z is bound to one model family and says so." |
| URL | https://example.org/w/docs/configuration | https://example.org/x/legal/terms | https://example.org/y/handbook/state | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

## Table 3 — Reconciliation

The denominator is the number of columns in Table 2. This table is where a thin fleet becomes
visible: a row filled for one system out of four is not a finding, it is a dispatch failure.

| row key | distinct answers | n of N | verdict |
|---|---|---|---|
| licence | 4 | 4 of 4 | stable |
| default tool set | 3 | 4 of 4 | stable |
| project memory file | 3 | 4 of 4 | stable |
| built-in permissions | 3 | 3 of 4 | contested |
| distinct from the underlying model | 2 | 4 of 4 | stable |

## Table 4 — Empirical

Has anyone measured this, as opposed to asserting it. Ask for the number, the sample, and the
sentence. An honest shortfall is a successful table; a row invented to fill it is not.

| finding | number | sample | verbatim sentence | URL | host_class | model held fixed? | verdict |
|---|---|---|---|---|---|---|---|
| W completes more tasks than X on a fixed suite | 62% vs 48% | 240 tasks, one model | "W resolved 62% of the suite against 48% for X, with the model held constant." | https://example.org/w/docs/configuration | publisher | yes | counted-and-reported |
| Y latency under load | 1.8 s median | 10,000 requests | "Median end-to-end latency was 1.8 seconds across ten thousand requests." | https://example.org/y/handbook/state | publisher | n/a | counted-and-reported |
| Z throughput | untraceable | not stated | "Z is substantially faster in practice." | https://example.org/z/readme | object-of-study | no | asserted-without-number |
| Head-to-head across all four | not found | not applicable | "No located study compares all four with the model held fixed." | https://press.example.org/four-widgets (publisher page: https://example.org/w/docs/configuration) | secondary | n/a | not-addressed |

## Where I looked (negatives)

Every `not-addressed` and `unverified` cell above names its search path here. A negative without a
search path is an unfinished cell wearing a verdict.

| cell | what was searched | outcome |
|---|---|---|
| Y, default tool set | the Y handbook, all pages under /handbook, plus the Y repository README | no page enumerates a default tool set |
| X, project memory file | the X reference, the X terms, and the X changelog for 2025 and 2026 | no per-project memory file described |
| Z, built-in permissions | the Z README, the Z repository issue tracker, and the Z discussion archive | no permissions model stated anywhere located |
| head-to-head, all four | three bibliographic databases and two preprint servers, 2024 to 2026 | no study holds the model fixed across all four |

## Unverified items

| item | reason |
|---|---|
| Z built-in permissions | no first-party page states a model; the search path is recorded above |
| S8 trade press figures | secondary host, and the publisher page it points at does not repeat the numbers |

## Audit notes

- Matching rule: a cell is filled only when a verbatim sentence and the URL hosting that exact sentence are both present.
- Companion type-run files: five, one per Table 2 row key, plus one empirical run per family.
- Coverage: empty matrix intersections, zero. Every intersection carries a token, a quote, a URL and a host class.
- Load-bearing claims opened by hand: the two Table 4 rows carrying numbers.
