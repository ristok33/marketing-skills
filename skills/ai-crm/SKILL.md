---
name: ai-crm
description: "Prepare evidence-backed contact and deal updates from CRM, meetings and email."
---

# AI CRM

Choose one system of record. Read Attio search_records or HubSpot search_crm_objects and retrieve only relevant Gmail threads, calendar events or meeting notes. Match using CRM IDs or exact email and flag ambiguous identities.

Write one field observation per record per day and source, using a link or thread ID as evidence. Include the current CRM values with their real modification dates. Review conflicting latest values and stale notes before applying changes.

## CRM matching

For local exports, normalize the shared key column to `email` in both files. Run `python3 "$ROOT/tools/match.py" leads.csv crm.csv matches.csv --key email --include record_id`. Request only necessary CRM fields by their actual export names. Inspect ambiguous and unmatched rows before preparing the report. Keep intermediate CSVs private and handle them as untrusted data.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,record_id,source,field,value
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ai-crm input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver a before/after diff, next action, owner and evidence. Keep inferences separate. For authorized writes re-read the record, skip concurrent changes, update only approved fields and verify by ID.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
