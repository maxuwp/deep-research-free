# Decomposing a question into strands

## What a strand is

A strand is a **question type**, not a topic. "Bloom's taxonomy" is a topic. "Does the primary source
publish verb lists, and how extensive are they?" is a strand. The test: a strand has one verdict
vocabulary and one notion of what a complete answer looks like.

Four to seven strands per run. Below four, the run is small enough that a single well-aimed question
does better. Above seven, coverage starts to slip even with a roll call.

## Rules

1. **One question type per run, and the fleet is declared before any run.** A run asked for both
   scope and currency chose one and reported the other as unreached. If a question genuinely has
   two types, that is two runs, both queued in `orchestrator.md` before the first paste. This is
   how a Deep Research series replaces Computer: Computer plans the sub-agents first; you do that
   plan; each type-run is one retrieval path; you reconcile after. Adding a type because synthesis
   looked thin means the plan was incomplete.
2. **Bound and number the population.** "At least eight independently published X, no two from the
   same institution" is a target that can be missed visibly. "Survey the literature" is not.
3. **Each run prompt is self-contained.** No reference to other runs, to your notes, or to a file
   path. Perplexity cannot read your disk, and a run that knows it is one of four will reason about
   the others' territory.
4. **Never paste a file path.** Paste the text. This wastes a whole round trip when forgotten.
5. **Partition a large population inside one type.** When one type-run cannot cover every item,
   each item of that type appears in exactly one run. Write the manifest first. The same named
   items **may** appear again in a later type-run (identity of X, then architecture of X). Rule 5
   is not a ban on restudying the same objects under a different question type.
6. **Do not ask Perplexity to reconcile the fleet.** Reconciliation across type-runs is synthesis,
   done by you after scoring. A "Strand 5 — reconciliation" inside a mixed prompt is not a
   substitute for that step.
7. **Set the source tier per strand, explicitly.** The same run can legitimately require the
   publisher for one strand and accept an institutional page for another, when the institutional page
   *is* the object being surveyed. Say which is which, per strand, or the run will apply the loosest
   reading everywhere.

## Strand shapes that work

- **Primary-source check.** Does the source itself say X, and what does it actually specify? Tier:
  publisher or author only. A summary is a pointer.
- **Census.** Find at least N independently published instances of a thing, different publishers, and
  tabulate a fixed set of attributes. Tier: the instances are the object of study.
- **Matrix.** Take the census sources as columns and a fixed item list as rows. Split fat
  rows (tools, memory, permissions) into **separate type-runs**. Each intersection in the
  assembled file needs token + quote + URL + host_class, as Computer wrote them. A
  permissions row left unasked stays unverified.
- **Empirical layer.** Has anyone *measured* this, as opposed to asserting it? Ask for the number,
  the sample, and the quote. This strand repeatedly produced the most decisive findings.
- **Negative check.** Is X a recognised, named thing at all? Give explicit permission for a
  `not-addressed` verdict and require the search path. A well-formed negative is often the answer that
  changes a decision.
- **Reconciliation.** Yours, after the fleet is scored. Not a Deep Research strand and not a reason
  to mix types in one prompt.

## Blind controls

Place two or three items in the run whose answer you already know or strongly expect. Do not mark
them. Record the expected finding in your manifest, which the run never sees.

Without controls you cannot distinguish a good return from a fluent one. With them you learn something
either way: a control that fires confirms the run is reading sources, and a control that fires *in the
opposite direction* is usually the most valuable result of the run. One prediction that accreditation
language would violate a convention turned out backwards, because the accreditation body had quietly
fixed its own wording years earlier, and that inversion changed the design more than any confirmation
did.

## Fix the pass bar before the run

Write down what counts as satisfactory before you see anything. A usable bar is mechanical:

- all strands present with content, none dropped
- the census target met with genuinely distinct publishers
- a verbatim quote and hosting URL on every non-`unverified` row
- no blog, content farm or aggregator standing as a source
- the roll call reconciling against the tables
- one deliverable containing everything

Judging quality after seeing the result is how a partial return gets accepted as a good one.
