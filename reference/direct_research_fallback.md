# Fallback when Deep Research / Computer / Pro is not authorised

If you have no paid subscription, the research quota is exhausted, or the
agentic mode is unavailable, **do not stop and do not invent tables**. Reconstruct Computer’s loop
with ordinary retrieval. The deliverable is still `templates/computer_report.md`.

This is slower and usually thinner than Deep Research. It can still reach the
**shape** of a Computer report. It cannot honestly claim Deep Research’s
source volume. Label the method line: `direct-retrieval fallback`.

## When to switch

- Deep Research / Computer button missing, greyed, or paywalled
- Mode selector will not stay on Deep research
- A run dies with a quota or login error
- Nobody has authorised a paid mode for this work

## Loop (same as Computer, different tools)

1. Write the empty Computer document (`templates/computer_report.md`).
2. For Table 1 (census): web search + open first-party pages. Bound N. Demand a
   roll call. Prefer publisher/author hosts. Aggregators are pointers.
3. For Table 2 (matrix): one fetch per cell, or one page that fills a column.
   Empty cell → another search, not a guess.
4. For Table 4 (empirical): search for measured numbers; if fewer than the
   target, write `not-addressed` with the query path.
5. Table 3 is yours: count distinct answers, n of N.
6. Score with `score_computer_report.py`. Backfill holes.
7. Load-bearing quotes: open the URL yourself.

Tools for this fallback (any available): `web_search`, page fetch/extract,
an ordinary browser (a fast conversational search is a locator only —
do not treat Pro Search as verification).

## Honesty line (required in the report)

> Method: direct-retrieval fallback. Deep Research / Computer was not available.
> Source count and depth are those of this fetch fleet, not of a Deep Research run.

Do not write “as if Deep Research” when it was not.
