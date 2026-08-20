# How to prompt Deep Research

Bought 2026-08-18. A mixed-type, 8k-character contract prompt produced a generated
file that restated the prompt and a 10k-character preview that died mid-Strand-2.
The same account's earlier Deep Research runs (e.g. the AI-review measurement
census) returned filled tables. The difference was the **question**, not the
contract.

## What Deep Research is

Perplexity's own product copy: it runs many searches, then **synthesises a
report**. Typical wall time is a few minutes. File-shaped deliverables
(spreadsheet, stub `.md` artifact, "one markdown file for download") are
Labs / Computer work. Asking Deep Research to "offer a file for download"
is how you get a Generated File that contains the query plus a recap.

Read the **answer on the page**. Export is optional and often is the query,
not the tables.

## What a working Deep Research question looks like

One **research question**, one **question type**, a **countable population**,
short columns. The successful review-census asked: *what has been measured,
give the number, the sample, and the sentence.* Every strand was that same
type. It did not ask for identity plus a matrix plus a leaderboard plus a
reconciliation.

Shape:

```
I need [one type of fact] about [named population], as of [date].
Usual blog comparisons are not enough; I need first-party pages or
measured numbers.

Start from these URLs (pointers, not answers):
- …

For each item, fill this table:
| col | col | verbatim quote | https URL | host_class | verdict |

Verdicts, nothing appended: …

A not-addressed row is a success if you name where you looked.

End with a row count. No introduction. No recommendations. No file.
```

Keep the prompt **shorter than the table you want back**. If the prompt is
longer than two screens, Deep Research will treat the prompt as the
document.

## Do not put these in a Deep Research prompt

- Five different jobs (identity, matrix, empirical, product-boundary, fleet
  reconciliation) in one query
- "Work the strands in parallel, then reconcile" (that is Computer)
- "Put the entire answer in one Markdown file and offer it for download"
- Ten-column cells that also demand quote + URL + host class + verdict
  inside every matrix intersection
- The full four-block run contract verbatim when the question is small

Keep host class, verbatim quote, and honest `unverified` — they work. Put
them in **ten lines**, not four blocks.

## Seed first-party starting URLs

A research mode retrieves from whatever ranks. If you care about publisher
documentation, name the pages as starting points inside the prompt: not
"prefer official sources", which is prose and lapses, but the actual URLs of
the reference, the licence file, the settings page, the permissions page.

Seed them **per run**, for the type that run owns. The permissions run gets
the permissions pages; the identity run does not need them. A run that was
never given a starting point for its own subject is the run that comes back
`unverified`, and that has happened often enough to be a rule rather than a
caution.

Seed the measurement layer separately. First-party pages rarely carry
independent numbers, so an empirical run needs pointers to whoever published
a comparison, and those are a different class of host.

A starting URL is a pointer. The quote must still come from a page that
hosts those exact words.

## One type per run (worked example: a product census)

These rows are an **opening fleet**, not a menu to pick from after run 1.
Write a prompt for each before submitting any. Full table: `orchestrator.md`.

| Run | Ask this | Do not also ask |
|---|---|---|
| Identity | What does the publisher call this product, and is it a harness or a model? | tools, scores |
| License | What terms or license does the publisher name? | tools, scores |
| Tools | What default tools does this publisher name? | memory, permissions |
| Memory | What project memory or instruction file does the publisher name? | tools, scores |
| Permissions | What built-in permissions, sandbox, or approval does the publisher name? | tools, scores |
| Contrast | Where two products in the set are easily confused, what does each publisher say each one is? | the rest of the set |
| Empirical, controlled | Who ran a controlled comparison with the variable of interest held fixed? | leaderboards |
| Empirical, published scores | Who published a scored comparison of two or more of them? | architecture |

Split a fat matrix into **one matrix-row per run**. Do not wait to see identity
before writing the permissions prompt.

## After the run

Score the **on-page tables**, not any file the mode offers you, unless you
have opened that file and seen the tables in it. An export named after your
query that turns out to be a recap of the query is not a return.

Then residual-backfill only cells a **declared** run left empty. Then assemble
the finished document **in the stacked shape**
(`templates/computer_report.md`, shape specimen:
`examples/specimen_report_shape.md`). Type-runs are the sub-agents. They are
not the finished object, and the research mode does not write it: you do.
Stop only when Tables 1–4 exist, every intersection has token + quote + URL +
host_class, negatives name a search path, and empirical rows from both
families are kept if either returned them.
