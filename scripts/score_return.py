#!/usr/bin/env python3
"""Score a Perplexity return against the run contract, mechanically, before reading it for content.

Perplexity's own Search-as-Code pipeline rejects aggregator URLs with a host predicate in code rather
than by asking the model to prefer good sources. This is the same move at our layer: the host test,
the verdict-token test, the citation-resolution test and the roll-call reconciliation run as code, so
the scorecard is computed rather than judged.

    python3 scripts/score_return.py RETURN.md --expect-rows 22 --strands 4

What it CANNOT check, and never claims to: whether the quoted sentence actually appears on the page
at the reported URL. That needs a fetch, and it is the step you should spend your own effort on.
"""
import argparse
import pathlib
import re
import sys
from urllib.parse import urlparse

# Closed verdict vocabularies seen in practice. Add your own with --verdicts.
KNOWN_VERDICTS = {
    "scope-accurate", "scope-too-broad", "scope-too-narrow", "superseded", "contested",
    "current", "not-current", "unverified",
    "counted-and-reported", "asserted-without-counting", "not-addressed",
    "named-in-literature", "described-without-a-name",
    "reliability-reported", "validity-reported", "both", "neither-found",
    "required-explicitly", "implied-not-required",
    "evidence-found", "only-alignment-evidence-found", "no-evidence-found",
    "found-primary", "found-secondary-only", "not-found",
    "stable", "absent", "avoid",
    "identity-clear", "identity-contested", "model-only",
    "specified", "specified-minimal", "absent-by-design", "method-absent",
    "publisher-aligned", "publisher-silent", "secondary-only",
}

HOST_CLASSES = ["publisher", "author", "object-of-study", "rehost", "secondary"]

# Named failure classes. A guard that names the error it expects is testable;
# "use good sources" is not.
DENY = {
    "researchgate.net": "upload aggregator",
    "academia.edu": "upload aggregator",
    "scispace.com": "paper aggregator, not the publisher",
    "pdfs.semanticscholar.org": "aggregator-hosted PDF, cite the publisher",
    "scribd.com": "document sharing site",
    "slideshare.net": "slide sharing site",
    "coursehero.com": "content farm",
    "studocu.com": "content farm",
    "intertekinform.com": "document reseller product listing",
    "techstreet.com": "document reseller",
    "sai-global.com": "document reseller",
}
DENY_SUFFIX = {".rip": "mirror domain, not the issuing agency"}

URL_RE = re.compile(r"https?://[^\s)\]<>\"'|]+")
FOOTREF_RE = re.compile(r"\[\^([A-Za-z0-9_-]+)\]")
FOOTDEF_RE = re.compile(r"^\[\^([A-Za-z0-9_-]+)\]:\s*(.+)$", re.M)
NUMREF_RE = re.compile(r"^\s*(\d+)\.\s+.*?\((https?://[^)\s]+)\)", re.M)


def host_of(url):
    h = (urlparse(url).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def norm(url):
    """Compare URLs by document identity, not host: a real failure was a footnote
    pointing at a different PDF on the same host."""
    u = url.strip().rstrip(".,;)").lower()
    return re.sub(r"^https?://(www\.)?", "", u).rstrip("/")


def table_rows(text):
    rows = []
    for line in text.splitlines():
        s = line.strip()
        if not (s.startswith("|") and s.count("|") >= 3):
            continue
        if re.fullmatch(r"\|[\s:|-]+\|", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cells and cells[0].lower() in {
            "#", "id", "no", "item", "verb", "term", "phrase", "stem",
            "harness", "metric", "claim", "comparison_or_metric", "quantity measured",
            "what was measured, or searched for", "source", "row",
        }:
            continue
        rows.append((s, cells))
    return rows


def footnote_map(text):
    m = dict(FOOTDEF_RE.findall(text))
    for num, url in NUMREF_RE.findall(text):
        m.setdefault(num, url)
    return m


def main():
    p = argparse.ArgumentParser()
    p.add_argument("report", type=pathlib.Path)
    p.add_argument("--expect-rows", type=int, default=0,
                   help="rows you expect across all tables; 0 skips the coverage test")
    p.add_argument("--strands", type=int, default=0, help="strands the prompt asked for")
    p.add_argument("--verdicts", default="", help="comma-separated extra verdict tokens")
    args = p.parse_args()

    if not args.report.exists():
        sys.exit(f"no such report: {args.report}")
    text = args.report.read_text(encoding="utf-8")
    rows = table_rows(text)
    notes = footnote_map(text)
    legal = KNOWN_VERDICTS | {v.strip() for v in args.verdicts.split(",") if v.strip()}

    denied, bare_hosts, no_url, no_quote, bad_tokens, unresolved = [], [], [], [], [], []
    hostclass_declared = {k: 0 for k in HOST_CLASSES}
    rehost_missing_canonical = []

    for raw, cells in rows:
        urls = URL_RE.findall(raw)
        low = raw.lower()

        # A denied host that the row itself declares as `rehost` or `secondary` AND pairs with a
        # second, canonical URL is contract-compliant, not a failure. The contract's whole design is
        # that a declared rehost is repairable; penalising it would punish the behaviour we asked for.
        declared_and_paired = (("rehost" in low or "secondary" in low) and len(urls) >= 2)
        for u in urls:
            h = host_of(u)
            for suffix, why in DENY_SUFFIX.items():
                if h.endswith(suffix) and not declared_and_paired:
                    denied.append((h, why))
            for bad, why in DENY.items():
                if (h == bad or h.endswith("." + bad)) and not declared_and_paired:
                    denied.append((h, why))

        # A bare hostname masquerading as a citation.
        if not urls and re.search(r"\b[a-z0-9-]+\.(edu|org|gov|com|ac\.uk)\b", low):
            bare_hosts.append(raw[:80])

        declared = [c for c in HOST_CLASSES if c in low]
        for c in declared:
            hostclass_declared[c] += 1
        # A rehost or secondary row must carry a second, canonical URL.
        if ("rehost" in low or "secondary" in low) and len(urls) < 2:
            rehost_missing_canonical.append(raw[:90])

        is_unverified = "unverified" in low
        if not urls and not is_unverified:
            no_url.append(raw[:80])
        if not any(q in raw for q in ('"', '“', '”')) and not is_unverified:
            no_quote.append(raw[:80])

        # Verdict check. A census row legitimately carries no verdict, so only flag a row that
        # reaches for a verdict and gets it wrong: the token appears as a substring but no cell
        # equals it exactly. That is the real defect, e.g. "scope-accurate (with a correction)".
        exact = any(c.strip().strip("`*_ ").lower() in legal for c in cells)
        mentions = any(v in low for v in legal)
        if mentions and not exact:
            bad_tokens.append(raw[:80])

        refs = FOOTREF_RE.findall(raw)
        if refs and urls:
            targets, missing = [], []
            for ref in refs:
                tgt = notes.get(ref)
                (targets.extend(URL_RE.findall(tgt)) if tgt else missing.append(ref))
            for ref in missing:
                unresolved.append(f"[^{ref}] has no definition")
            if targets and not ({norm(t) for t in targets} & {norm(u) for u in urls}):
                unresolved.append(f"row cites {urls[0]} but its footnote(s) resolve to {targets[0]}")

    declared_total = sum(hostclass_declared.values())

    def block(name, items, limit=8):
        print(f"{name:<26}: {len(items)}")
        for i in list(dict.fromkeys(items))[:limit]:
            print(f"    {i if isinstance(i, str) else i[0] + ' - ' + i[1]}")

    print(f"report                    : {args.report}")
    print(f"rows parsed               : {len(rows)}"
          + (f" of {args.expect_rows} expected" if args.expect_rows else ""))
    if args.strands:
        found = len(re.findall(r"(?im)^#*\s*strand\s*\d", text))
        print(f"strand headings found     : {found} of {args.strands} asked for")
    # Hard failures: unambiguous whatever the table shapes are.
    print("\n-- hard failures --")
    block("denied hosts", denied)
    block("citation mismatches", unresolved)
    block("bare hostnames as citation", bare_hosts)
    block("rehost/secondary missing canonical URL", rehost_missing_canonical)

    # Signals: a census or matrix table legitimately has rows with no quote, no URL and no verdict,
    # so these are counts to eyeball, not verdicts. The scorer does not know which table is which,
    # and should not pretend to.
    print("\n-- signals, review by eye --")
    block("rows with no URL", no_url, limit=4)
    block("rows with no quote", no_quote, limit=4)
    block("verdict token with something appended", bad_tokens, limit=4)
    print(f"host classes declared     : {declared_total} "
          + ", ".join(f"{k}={v}" for k, v in hostclass_declared.items()))
    if declared_total and declared_total != len(rows):
        print(f"    WARN host-class declarations ({declared_total}) do not match rows ({len(rows)});"
              " the contract requires them to sum to the row total")
    print("open item                 : quote-hosted-at-URL is NOT checked; verify by hand on a sample")

    short = args.expect_rows and len(rows) < args.expect_rows
    fail = bool(denied or unresolved or bare_hosts or rehost_missing_canonical or short)
    if short:
        print(f"\nFAIL: {args.expect_rows - len(rows)} row(s) missing")
    print("\nRESULT:", "FAIL" if fail else "PASS (hard checks only; read the signals too)")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
