# Why each rule exists

Every rule in this skill was bought by a failure in a real run. They are recorded here so the rules
can be argued with, and so nobody drops one because it looks like boilerplate. Four runs, 2026-07-31
to 2026-08-01, against a grounding audit for an educational plugin.

| Rule | The failure that bought it |
|---|---|
| Bound and number the population; demand a roll call | Given 29 items, a run delivered 15 and declared the other 14 unreached. Honest, and useless as a census. Bounding fixed it completely on every later run |
| One question type per run | A prompt asking for both scope and currency got scope, with currency reported as not run. The run picked, and picked reasonably |
| Deep Research series replaces Computer | A later session put five types (identity, matrix, empirical, product-boundary, fleet reconciliation) into one Deep Research prompt to "mimic Computer". That is still one mixed run. Computer's fan-out is several type-runs plus synthesis outside Perplexity |
| Deep Research is a report engine, not a file factory | The same mixed prompt also asked for "one Markdown file for download". The Generated File restated the query. The on-page preview truncated mid-Strand-2. Official product copy: Deep Research synthesises a report; Labs/Computer make files. Do not ask Deep Research to deliver a file |
| Prompt shorter than the table | An 8k contract dump was longer than the table it wanted. Deep Research treated the prompt as the document. The same account's measurement census, with a short question and one type, returned filled tables |
| Finished means the whole document shape | Four measured fan-out reports ran 15–35 KB with numbered sources, a filled matrix, reconciliation, and empirical rows. Declaring a series “done” after four thin tables plus a prose synthesis does not match that bar. `examples/specimen_report_shape.md` carries the anatomy |
| Copy Computer’s loop, not Computer’s button | Official Computer: outcome → sub-agents → coverage backfill → one document (Help Center; Introducing Computer; Deep Research now in Computer; Search as Code CVE case). Standalone Deep Research is the sub-agent. Asking it to “offer a file” skips the Computer document step. The skill must write Table 1–4 locally after the series |
| Verbatim quote plus the URL hosting it | A row cited a canonical organisation page while its quote came from two commercial blogs reached through footnotes |
| Citations must resolve, row URL governs | A row's inline link pointed at one paper while its footnote resolved to a different one on the same host. Host-level checking misses this; compare documents, not domains |
| Closed verdict tokens, nothing appended | Returns invented `scope-accurate (with a correction)` and `scope-accurate (CRAAP currency flagged)`, which cannot be counted or compared |
| Include a `contested` token | A run marked something `superseded` while its own note said "contested, not superseded outright". Without the token, a live dispute has to be reported as settled |
| Host class, self-declared, with canonical URL for rehost and secondary | A run cited a personal website for a book, a college mirror for a standards guide, and a university page quoting an author instead of the author, with a prose rule against all three in the prompt. Prose cannot prevent this. Declaration makes it countable and repairable |
| Rows per strand, then the total | A roll call reported 27 rows against 23 in its tables, and misnamed which row was short |
| Host-class counts must sum to the row total | Added after the previous fix worked. The host-class tally, added at the same time with no reconciliation rule, drifted by three on its first use. Every self-report field needs its own rule |
| One Markdown file, no CSV substitute | A download produced a CSV of the first table only. Four tables, two strand answers and a roll call had to be re-transcribed by hand |
| Full URLs inside the cell | The same export reduced every URL to a bare hostname, and a second table's to publisher names |
| Deliver any file you reference | A table's footnote cited a companion file holding the per-source verbatim text. It was never delivered |
| An honest `unverified` beats a plausible answer; permit negatives explicitly | Runs given the permission returned usable negatives with their search paths. The strongest single finding across four runs was a well-formed negative |
| Never paste a file path | A run was lost to pasting a local path. Perplexity cannot read your disk |
| Blind controls, recorded outside the prompt | Without them there is no way to distinguish a good return from a fluent one |
| Verify load-bearing claims yourself | Two verifications changed conclusions: one recovered a benchmark the run omitted that made its headline percentage meaningful, and one found that a run's central conclusion rested on documents written against a retired version of the standard, which inverted the finding |
| Ask the expensive mode to retrieve, not to summarise | Both Computer runs cost about a third of the budgeted credits, because analysis happened outside them |
| Seed the deep pages, not only the overviews | A four-run series left one whole matrix row `unverified` across three of four products. A later pass filled it immediately from each publisher's settings and sandbox pages. Nothing was hidden; those URLs were simply never seeded, and no run owned that row |
| Seed a repository's own files, not only its front page | One product's tool list was `unverified` for a whole series, then turned out to be stated plainly in a README inside the repository. Treat a raw-content host as a rehost of the canonical blob URL and record it as one |
| Seed the measurement layer separately from the first-party layer | The controlled comparisons and the published leaderboards were found by different passes on the same question. Each family saturates on its own vocabulary; neither surfaces the other. Both belong in the opening fleet |
| Score a stacked matrix on its own terms | The fan-out shape is one mini-table per matrix row: token, quote, URL, host_class down the first column, the compared items across the header. A scorer written for ordinary rows sees *nothing* in it, so a report missing three of four columns can score clean. Check it transposed, and report each hole by row key and column |
| Orchestrate the fleet before the first query | The paid mode's first visible act was a four-step plan: publisher docs, head-to-head, tables, file. The hand-run series instead discovered its next question from the last return, and one matrix row never got a run at all. Matching the finished markdown cannot recover retrieval that was never dispatched. Declare every matrix row and both empirical families, write every prompt, then start (`orchestrator.md`) |

## The one piece of vendor documentation that shaped the design

Perplexity's own prompt guide states that source, date and region constraints belong in the retrieval
parameters rather than in prose, because "Parameters are applied by the search backend on every call,
while prose-based filters are interpreted by the model and may not carry through every turn of the
loop."

That is a first-party statement that the prose source rules in this contract are the weaker
instrument. Where API access exists, use `search_domain_filter` and stop relying on prose. Where it
does not, the host-class declaration is the workaround: it does not prevent the wrong host, it makes
the wrong host visible.

## The comparison worth knowing before you spend anything

The same four verification questions were run through Perplexity Pro Search and through direct
retrieval by an agent that fetches and reads the source. Pro Search cited the original publication in
zero of four; direct retrieval won three and returned an honest `unverified` on the fourth rather than
cite a course page. Two of Pro Search's four verdicts were contradicted by the primary source.

The difference is structural. Pro Search reports what pages say about a source. Opening the source is
a different act, and no prompt makes the first into the second.
