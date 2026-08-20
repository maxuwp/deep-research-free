# Rubric for a Computer-level report

Run `python3 scripts/score_computer_report.py REPORT.md` before calling a
series done. `score_return.py` scores **one type-run table**. This rubric
scores the **assembled document**.

Shape specimen: `examples/specimen_report_shape.md`. Its rows are **fabricated**
and say so; it is the target's anatomy, not a source. Empty shell:
`templates/computer_report.md`. Assembly must match the specimen's stacked matrix,
not a token-only one.

## Hard fail (script: RESULT FAIL)

| Check | Pass if |
|---|---|
| Not a prompt echo | At least two markdown tables, and at least a quarter of the non-blank lines are table |
| Sources | At least one resolvable `https://` URL in the file |
| Coverage | No empty cell in any table. **Stacked mini-tables are checked transposed**, field by field across the columns, and each hole is reported as `row key: field empty for column` |
| Rehost/secondary | Those **source** rows carry a second, canonical `https://` URL. A stacked `host_class` row only names the class and is excluded by design |
| Denied hosts | No aggregator/reseller as the sole citation (same deny list as `score_return.py`) |

The coverage check runs over **every** table, not the second one. It was inert once: every row
of a stacked mini-table starts with a field name the row filter drops, so a report missing three
of four columns scored `PASS` with `empty cells: 0`. `tests/test_score_computer_report.py` holds
that case as a fixture. Run it after touching the scorer.

## Soft fail (script: WARN; series not done until fixed or waived)

| Check | Pass if |
|---|---|
| Reconciliation | A table or section that counts distinct answers / n of N |
| Stacked matrix | Token rows have sibling quote and URL rows |
| Host class on sources | Table 1 header includes `host_class` |
| Empirical | If `--empirical`, at least one row with a number and a sample, or an explicit shortfall |
| Size | Typically ≥ 8 KB of tables (specimens 15–35 KB). Below 8 KB is a WARN, not a hard fail, if tables are complete |
| Quotes | At least two table cells carry a quoted sentence of real length. **Per-row quote presence is not machine-checked** — a row that should carry a quote and does not is caught by you, not by the script |

## Not scored here (you still do)

Whether the quoted sentence actually appears at the URL. That is a fetch. And whether every
row that should carry a quote does; the script counts quoted cells, it does not pair them to
verdicts. A `RESULT: PASS` on this rubric is structural Computer-shape, not truth.
