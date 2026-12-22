---
name: tam-database
description: "Maintain a local account database with domain normalization, provenance and field history."
---

# TAM Database

Export company records from the primary CRM, or use a supplied prospect list. Convert each known attribute to a separate row with source and observation date. Preserve original input and append new observations to that ledger on each refresh.

Review subsidiaries, redirects and shared domains before grouping. The latest dated value wins per domain and field. Conflicting same-day values remain blank for review. Keep the ledger as the source for future imports.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,domain,source,field,value
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" tam-database input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver the current table, change log, unresolved ownership conflicts and stale records. Provide an import preview keyed to the CRM company ID before any authorized sync.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
