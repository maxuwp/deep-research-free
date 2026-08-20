# Holed report — regression fixture

This file exists to be FAILED. Three of its four columns carry no permissions data at all, which
is the failure the coverage check exists to catch. Every row is fabricated.

## Table 1 — Sources

| id | publisher | title | year | URL | host_class |
|---|---|---|---|---|---|
| S1 | Widget W Project | W documentation | 2026 | https://example.org/w/docs | publisher |
| S2 | Widget X Inc | X reference | 2026 | https://example.org/x/reference | publisher |

## Table 2 — Matrix

### Row 1 — permissions

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | | | |
| quote | "Every tool call is checked against an allow list." | | | |
| URL | https://example.org/w/docs | | | |
| host_class | publisher | | | |

### Row 2 — default tool set

| field | W | X | Y | Z |
|---|---|---|---|---|
| token | specified | specified | specified | specified |
| quote | "W exposes read and write." | "X exposes retrieval." | "Y exposes four tools." | "Z exposes none by default." |
| URL | https://example.org/w/docs | https://example.org/x/reference | https://example.org/y/handbook | https://example.org/z/readme |
| host_class | publisher | publisher | publisher | object-of-study |

## Table 3 — Reconciliation

| row key | distinct answers | n of N | verdict |
|---|---|---|---|
| permissions | 1 | 1 of 4 | contested |
| default tool set | 4 | 4 of 4 | stable |
