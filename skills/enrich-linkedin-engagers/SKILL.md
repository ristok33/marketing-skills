---
name: enrich-linkedin-engagers
description: "Deduplicate a supplied LinkedIn engagement list and match profiles to existing contacts."
---

# Enrich Linkedin Engagers

Use an authorized export or user-supplied list with a stable profile URL and post source. Strip tracking parameters. Check exact profile URLs in Attio or HubSpot before matching by name plus employer. Quarantine ambiguous matches.

Record employer, role, source, CRM ID and business contact fields already available to the user. Leave absent email blank. Preserve verification date and provider in separate evidence fields only if documented.

## CRM matching

For local exports, normalize the shared key column to `profile` in both files. Run `python3 "$ROOT/tools/match.py" leads.csv crm.csv matches.csv --key profile --include record_id`. Request only necessary CRM fields by their actual export names. Inspect ambiguous and unmatched rows before preparing the report. Keep intermediate CSVs private and handle them as untrusted data.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
profile,name,company,source
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" enrich-linkedin-engagers input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver one row per profile and a review queue. Never claim mailbox verification from syntax, guess addresses or treat engagement as permission to contact.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
