# Synthesising a return

Synthesis is a new authoring layer, and it is where an honest fleet of runs can still produce a
dishonest report. Everything below exists to stop that.

Do not open this file until the **declared fleet** has returned
(`reference/orchestrator.md`). Synthesis copies from type-runs. It does not
replace a permissions run that was never dispatched.

## The finished object is Computer-shaped

After the contract below, emit one markdown file in the shape in
`computer_level_output.md` and `templates/computer_report.md`, matching
`examples/harness_census_computer.md`: Table 1 Sources with host_class, Table 2
as stacked mini-tables (token, quote, URL, host_class per column), Table 3
Reconciliation (n of N), Table 4 Empirical with model-held-fixed, a negative
search path, Unverified items, audit notes. That is what Perplexity Computer
delivered on a measured product census. A token-only matrix or a narrative
“what we learned” note is not a substitute. Union empirical families instead of
keeping only the last run’s bake-offs or only the series’ leaderboards.

## The contract

1. **Roll call by item id, not by count.** Reconcile the returned rows against your manifest item by
   item. "22 rows returned, 22 expected" is a count that a duplicate satisfies.
2. **Citations are copied, never re-typed and never re-derived.** Every URL and every quote in the
   synthesis is a byte copy from the return.
3. **Every claim carries its `run-id : row-id`.** A claim that cannot name one does not belong.
4. **The synthesiser adds no sources of its own,** except where it has personally opened one, and then
   it says so explicitly. Mark those `[verified here]`.
5. **Disagreements are preserved, not resolved.** Where two runs conflict, carry both rows forward and
   name the conflict. Picking a winner during synthesis destroys the evidence that there was a call to
   make.
6. **Keep the raw return, unedited, beside the synthesis.** A later reader who sees only the synthesis
   cannot audit it.

## Evidence levels

Tag every claim before anyone uses it. This is the distinction between a well-formed table and a
verified one, and skipping it is how projects end up gating on a sentence somebody wrote about their
own conduct.

| Level | Meaning |
|---|---|
| **grounded** | you opened the document and read the quote yourself |
| **recomputed** | derived by you from grounded operands |
| **cross-checked** | two sources agree, but they share an authoring provenance |
| **independently reviewed** | a separate party with separate sources reached the same result |
| **asserted** | the run says so, and nothing behind it has been opened |

A run's quoted claim is `asserted`, however plausible and however well cited. That is not an insult to
the run; it is the accurate label. **Only `grounded` and `independently reviewed` claims should carry
a decision.** Anything a plan, a gate, or a spend depends on gets opened by you first. This is usually
one or two fetches, and it has repeatedly changed the conclusion.

## Verifying, in practice

- Publisher sites frequently block automated fetching. When a fetch returns binary or 403, the PDF is
  often still saved locally by the fetch layer, and can be decompressed and searched directly. This
  recovered the two most load-bearing quotes across four runs.
- Prefer the free full text (institutional repositories, ERIC, PMC, publisher open access) over the
  paywalled canonical page when checking a number. Note which you read.
- When you verify, look for what the run *did not* report as well as what it did. Two of the most
  useful findings across four runs were sentences adjacent to the quoted one: a benchmark that made a
  percentage meaningful, and a named grouping that turned a finding into a design.

## Correcting the return

Expect to correct one thing per run, and say so plainly in the synthesis rather than silently fixing
it. Real examples:

- A verdict marked `stable` on the strength of two sources, where the prompt's own rule set the floor
  at two. Recorded instead as "weakly attested, n = 2".
- A conclusion that accreditation practice did not follow a convention, drawn from documents written
  against a **retired** version of the criteria. The issuing body had itself adopted the convention
  when it revised them, which inverts the finding.
- A roll-call total that did not match the tables.

None of these is a reason to distrust the run. They are the reason the synthesis step exists.

## Drawing a conclusion once

When three runs across three separate literatures point the same way, say so deliberately, in one
place, rather than three times by accident. A pattern stated once as a finding is actionable. The same
pattern re-derived in three separate write-ups reads as three unrelated caveats and changes nothing.
