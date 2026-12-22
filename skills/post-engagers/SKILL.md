---
name: post-engagers
description: "Monitor repeated post engagement exports and identify new and returning profiles."
---

# Post Engagers

Collect authorized post exports with profile URL, post permalink, action and observation date. Use stable canonical post links. Append each dated snapshot to the local input ledger and rerun over all dates.

Compare first_seen to the previous observation cutoff and count distinct posts per profile. Observations count snapshots and can repeat a single action. Check CRM matches using enrich-linkedin-engagers for newly observed profiles.

## CRM matching

For local exports, normalize the shared key column to `profile` in both files. Run `python3 "$ROOT/tools/match.py" leads.csv crm.csv matches.csv --key profile --include record_id`. Request only necessary CRM fields by their actual export names. Inspect ambiguous and unmatched rows before preparing the report. Keep intermediate CSVs private and handle them as untrusted data.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,post,profile,action
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" post-engagers input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver new, returning and unresolved lists with source links. For recurring runs specify the import location and cadence. Fresh exports are required unless an authorized feed is connected.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
