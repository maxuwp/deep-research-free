#!/usr/bin/env python3
"""Rubric for an assembled Computer-level report (not a single type-run table).

    python3 scripts/score_computer_report.py REPORT.md [--empirical] [--min-bytes 8000]

Hard FAIL vs WARN is documented in reference/report_rubric.md.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

DENY = {
    "researchgate.net", "academia.edu", "scispace.com", "scribd.com",
    "slideshare.net", "coursehero.com", "studocu.com",
}
URL_RE = re.compile(r"https?://[^\s)\]<>\"'|]+")

# A stacked mini-table is the shape a fan-out research mode produces: one table per matrix row
# key, transposed, so the FIELD names run down the first column and the compared items run
# across the header. Its rows all begin with token / quote / URL / host_class, which is
# exactly what data_rows() drops, so a coverage check written for ordinary rows sees
# nothing at all in it. Detect it and check it on its own terms.
STACKED_FIELDS = {"token", "quote", "url", "host_class", "host class"}


def cells_of(line: str) -> list[str]:
    return [c.strip() for c in line.strip("|").split("|")]


def tables(text: str) -> list[tuple[str, list[str]]]:
    """Each table, paired with the nearest heading above it.

    The heading is the matrix row key on a stacked mini-table, and naming it is the
    difference between "empty cells: 3" and "Row 5 permissions: columns B, C, D".
    """
    chunks, cur, heading, cur_heading = [], [], "", ""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and s.count("|") >= 3:
            if not cur:
                cur_heading = heading
            cur.append(s)
            continue
        if cur:
            chunks.append((cur_heading, cur))
            cur = []
        if s.startswith("#"):
            heading = s.lstrip("#").strip()
    if cur:
        chunks.append((cur_heading, cur))
    return chunks


def is_stacked(table: list[str]) -> bool:
    firsts = {cells_of(s)[0].lower() for s in table if not re.fullmatch(r"\|[\s:|-]+\|", s.strip())}
    return "token" in firsts and bool(firsts & (STACKED_FIELDS - {"token"}))


def stacked_holes(heading: str, table: list[str]) -> list[str]:
    """Empty intersections in a stacked mini-table, named by row key and column."""
    rows = [cells_of(s) for s in table if not re.fullmatch(r"\|[\s:|-]+\|", s.strip())]
    if not rows:
        return []
    header = rows[0]
    key = heading or (header[0] if header[0] else "matrix row")
    holes = []
    for r in rows[1:]:
        field = r[0].lower()
        if field not in STACKED_FIELDS:
            continue
        for i, c in enumerate(r[1:], start=1):
            if c:
                continue
            col = header[i] if i < len(header) and header[i] else f"column {i}"
            holes.append(f"{key}: {field} empty for {col}")
    return holes


def data_rows(table: list[str]) -> list[str]:
    out = []
    for s in table:
        if re.fullmatch(r"\|[\s:|-]+\|", s.strip()):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cells and cells[0].lower() in {
            "#", "id", "item", "verb", "term", "phrase", "harness", "metric",
            "claim", "finding", "anchor", "source", "publisher", "row",
            "token", "quote", "url", "host_class", "host class",
        }:
            continue
        # A stacked table often has a blank first header cell: | | A | B | C |
        if cells and cells[0] == "":
            continue
        out.append(s)
    return out


def host_of(url: str) -> str:
    h = (urlparse(url).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("report", type=Path)
    p.add_argument("--empirical", action="store_true")
    p.add_argument("--min-bytes", type=int, default=8000)
    args = p.parse_args()
    if not args.report.exists():
        sys.exit(f"no such report: {args.report}")
    raw = args.report.read_bytes()
    text = raw.decode("utf-8")
    tbls = tables(text)
    hard, warn = [], []

    if len(tbls) < 2:
        hard.append(f"tables: {len(tbls)} (need ≥2: sources + matrix)")

    # Prompt echo: a return that restated the query rather than answering it. Measured as
    # how little of the file is table, because the old test keyed on one literal opening
    # phrase and could only fire in a case the table count already caught.
    table_lines = sum(len(t) for _, t in tbls)
    body_lines = len([l for l in text.splitlines() if l.strip()])
    if body_lines and table_lines / body_lines < 0.25 and len(tbls) < 3:
        hard.append(
            f"looks like a prompt echo: {table_lines} of {body_lines} non-blank lines are table"
        )

    has_https = bool(URL_RE.search(text))
    if not has_https:
        hard.append("no https:// URL in the file")

    # Coverage, over EVERY table rather than the second one. A stacked mini-table is
    # transposed, so its holes are found by field and column, not by scanning data rows;
    # checking it as an ordinary table finds nothing, because every one of its rows starts
    # with a field name that data_rows() drops.
    empty = []
    for heading, tbl in tbls:
        if is_stacked(tbl):
            empty.extend(stacked_holes(heading, tbl))
            continue
        for row in data_rows(tbl):
            cells = cells_of(row)
            if any(c == "" for c in cells):
                label = f"{heading}: " if heading else ""
                empty.append(label + row[:90])
    if empty:
        hard.append(f"empty matrix cells: {len(empty)}")
        for e in empty[:8]:
            print("    empty:", e)
        if len(empty) > 8:
            print(f"    ... and {len(empty) - 8} more")

    denied = []
    # A denied host fails only when it is a row's SOLE citation; paired with a canonical
    # URL it is the declared rehost the contract asks for.
    unpaired = []
    for heading, tbl in tbls:
        if is_stacked(tbl):
            # A stacked host_class row only names the class; the rubric excludes it from
            # the canonical-URL check by design.
            continue
        for row in data_rows(tbl):
            urls = URL_RE.findall(row)
            cells = [c.lower() for c in cells_of(row)]
            # A host_class cell either IS the class or is the class followed by its
            # canonical URL. Matching any cell that merely begins with the word caught
            # prose: "secondary host, and the publisher page does not repeat the numbers"
            # was read as a host-class declaration and hard-failed a correct row.
            host_cell = any(
                c in {"rehost", "secondary"}
                or (c.startswith(("rehost", "secondary")) and "http" in c)
                for c in cells
            )
            if host_cell:
                if len(urls) < 2:
                    label = f"{heading}: " if heading else ""
                    unpaired.append(label + row[:90])
                continue
            if urls and all(
                host_of(u) in DENY or any(host_of(u).endswith("." + b) for b in DENY)
                for u in urls
            ):
                denied.append(host_of(urls[0]))
    if unpaired:
        hard.append(f"rehost/secondary missing canonical URL: {len(unpaired)}")
        for u in unpaired[:8]:
            print("    unpaired:", u)
    if denied:
        hard.append(f"denied hosts as sole citation: {sorted(set(denied))}")

    recon = bool(re.search(r"(?i)reconcil|n of n|distinct", text))
    if not recon:
        warn.append("no reconciliation section/table")

    first = tbls[0][1] if tbls else []
    header0 = first[0].lower() if first else ""
    if "host_class" not in header0 and "host class" not in header0:
        warn.append("Table 1 header has no host_class column")

    has_token = bool(re.search(r"(?mi)^\|\s*token\s*\|", text))
    has_quote_row = bool(re.search(r"(?mi)^\|\s*quote\s*\|", text))
    has_url_row = bool(re.search(r"(?mi)^\|\s*url\s*\|", text))
    if has_token and not (has_quote_row and has_url_row):
        warn.append("stacked matrix token rows without sibling quote and URL rows")
    if not has_token:
        warn.append("no stacked matrix (token/quote/URL rows); a fan-out report uses that shape")

    if args.empirical:
        if not re.search(r"(?i)empirical|counted-and-reported|not-addressed", text):
            warn.append("--empirical set but no empirical table or shortfall")

    if len(raw) < args.min_bytes:
        warn.append(f"size {len(raw)} bytes < {args.min_bytes} (specimens 15–35 KB)")

    # Count quoted SENTENCES in table cells, not every double-quote character in the file.
    quoted_cells = len(re.findall(r'\|[^|]*["“][^"”|]{12,}["”][^|]*\|', text))
    if quoted_cells < 2:
        warn.append(f"quoted sentences in table cells: {quoted_cells} (expected one per verified row)")

    print(f"report     : {args.report}")
    print(f"bytes      : {len(raw)}")
    print(f"tables     : {len(tbls)}")
    print(f"empty cells: {len(empty)}")
    print("\n-- hard --")
    if not hard:
        print("none")
    else:
        for h in hard:
            print(" ", h)
    print("\n-- warn --")
    if not warn:
        print("none")
    else:
        for w in warn:
            print(" ", w)
    print("\nopen item  : quote-at-URL is NOT checked")
    fail = bool(hard)
    print("\nRESULT:", "FAIL" if fail else "PASS (shape only; read WARNs)")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
