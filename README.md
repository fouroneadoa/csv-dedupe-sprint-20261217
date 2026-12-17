# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fouroneadoa/csv-dedupe-sprint-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fouroneadoa/csv-dedupe-sprint-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short Node program (`main.mjs`, emitted as the entry text) that deduplicates
CSV rows: the header is printed once unchanged, exact duplicate data rows are
removed keeping the first occurrence in original order, rows are compared as
whole lines, a single trailing empty line is ignored, and every output line
ends with a newline.

## How it works

- One O(n) `indexOf('\n')` scan over the file in place — no `split`/`join`
  arrays, O(unique rows) memory for the `Set`.
- Files are read and written as `latin1`, which maps each byte 1:1, so UTF-8
  (and any other bytes) pass through byte-exact with zero decode cost.
- Whole-line comparison: quoted commas stay intact, no CSV parsing.
- The header is printed once and never enters the `Set`, so a data row equal
  to the header survives exactly once.
- One `Set` probe per row: `add()` grows `size` only on a first occurrence.
- Output is built by rope append (`out += row`), flattened once at write.
- CRLF input is normalised to LF; a final line without a newline is still
  processed and terminated.

## Run

`main.py` (stdlib only) writes the entry program to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (fallback `$OUT_DIR`, then `/output`):

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The emitted `main.mjs` then runs as:

```sh
node main.mjs            # every /input/<id>.in -> /output/<id>.out
node main.mjs <id>       # /input/<id>.in -> /output/<id>.out
node main.mjs in.in out.out
```

## Verification

- Differential-tested against an independent split-based reference on edge
  cases (empty file, header-only with/without newline, blank rows, CRLF,
  quoted commas, UTF-8 and raw non-UTF-8 bytes, header-equal data rows,
  missing final newline) plus 60 random cases, two runs each: all matched.
- Benchmarked (median of 7) against split+Set+join and split+Set+rope on
  ~13–15 MiB corpora: fastest on duplicate-heavy short rows, all-unique rows
  and all-same rows, and within noise on duplicate-heavy long rows.
