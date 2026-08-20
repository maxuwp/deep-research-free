# The run contract

Four blocks. Paste them verbatim into every run prompt, after the strands. They are not a summary of
the rules, they are the rules, and each one exists because a run failed without it. The failures are
in `lessons.md`.

---

## Block A, output discipline

> Build an evidence table, not a report. Do not write an introduction, a discussion section, or a
> conclusion, and do not recommend anything. Begin with the first table. A compact set of filled
> tables is a complete success; a long essay is a failure even if everything in it is true.
>
> Report what the sources say. Do not tell me which source is correct and do not recommend a course
> of action.

Deep Research is built to produce a long synthesised report, so the length reward has to be inverted
explicitly. This is the single highest-leverage line in the contract.

---

## Block B, evidence rules

> Every claim carries a VERBATIM QUOTE in quotation marks and the FULL URL of the page hosting those
> exact words, written as plain text beginning with https:// inside the cell. Not a canonical topic
> page, not an organisation's home page, not a bare hostname.
>
> Every cited row also carries a HOST CLASS, which you assign yourself, from exactly this list:
>
> publisher = the publisher, journal, or issuing body's own domain
> author = the author's own site or their institution's page for that work
> object-of-study = a page that IS the thing being surveyed, such as an institutional rubric in a
> census of institutional rubrics
> rehost = a genuine, complete copy of the real document on somebody else's domain
> secondary = a source quoting or summarising the document rather than being it
>
> If a row's host class is rehost or secondary, GIVE THE CANONICAL PUBLISHER URL IN THE SAME CELL,
> even if it is paywalled or you could not open it. Say which one you actually read. A labelled
> rehost is usable; an unlabelled one is not.
>
> If you cannot produce both a verbatim quote and the URL hosting it, the verdict is unverified and
> you say what blocked you. A confident, plausible answer with no traceable quote is worse than an
> honest unverified and will be discarded.
>
> Blogs, SEO pages, content farms, aggregators and document resellers are pointers, not sources. Use
> them to find the document, then cite the document.
>
> For every row marked unverified, name the single specific next query or document you would try.

The last line converts a dead end into a queue. Perplexity's own pipeline measures coverage mid-run
and backfills; a one-shot prompt cannot, so it should at least hand you the next query.

---

## Block C, the roll call

> Close with this check, and write nothing after it.
>
> - ROWS PER STRAND, one line each, then the total. Count the rows in your own tables; do not report
>   a figure you have not counted.
> - Strands completed: __ of __. Name any strand you did not reach. Do not omit a strand silently.
> - Rows carrying both a verbatim quote and its hosting URL: __ of __.
> - Rows by host class: publisher __, author __, object-of-study __, rehost __, secondary __. THESE
>   COUNTS MUST SUM TO THE ROW TOTAL. If a row could take more than one class, list it once under its
>   primary class.
> - Sources I could not open, and what blocked each.
> - Any row where my verdict token and my prose disagree, name it, or write "none".

Every self-report field needs its own reconciliation rule or it drifts. A run once reported 27 rows
against 23 in its tables. Adding "rows per strand then the total" fixed that on the next run, and the
host-class tally, added at the same time without a reconciliation rule, promptly drifted by three.
The capitalised sentence above is the fix.

---

## Block D, delivery

> Put the ENTIRE ANSWER IN ONE MARKDOWN FILE and offer that file for download. It must contain every
> table and every section asked for above, in order, with nothing left behind in the chat window. Do
> not split the answer across several files, and do not deliver a table as a CSV: a CSV export
> carries one table and silently drops everything else.
>
> If you reference any other file in your answer, deliver that file too. A file named but not
> delivered is a claim with nothing behind it.
>
> If a separate list, CSV or spreadsheet is also useful, produce it IN ADDITION TO the complete
> Markdown file, never instead of it.

Block D is unnecessary when you drive the browser yourself and read the answer off the page, which is
the recommended path. Keep it in prompts a human will paste and export by hand.

---

## Verdict tokens

Give every strand a closed set of verdict tokens and say "with nothing appended". Runs otherwise
invent qualified forms such as `scope-accurate (with a correction)`, which cannot be counted.

Useful sets, adapt per strand:

- Scope checks: `scope-accurate`, `scope-too-broad`, `scope-too-narrow`, `superseded`, `contested`,
  `unverified`
- Status checks: `current`, `not-current`, `unverified`
- Existence and evidence checks: `counted-and-reported`, `asserted-without-counting`, `not-addressed`,
  `unverified`
- Reliability checks: `reliability-reported`, `validity-reported`, `both`, `neither-found`

Include `contested` wherever the honest answer might be "correctly cited and within scope, but under
active published challenge". Without that token a run is forced to call a live dispute settled.
