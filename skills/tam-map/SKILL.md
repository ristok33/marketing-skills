---
name: tam-map
description: "Prioritize a target account list using customer fit and dated buying signals."
---

# TAM Map

Build the ideal customer profile from the brief and confirmed won accounts in Attio or HubSpot. Find candidates through company sites, public directories, search or supplied lists. Exclude existing customers and suppressed accounts. Keep one row per distinct domain.

Score fit 0–5 by counting documented matches on sector, geography, size, use case and buyer. Score signals from 0 for none to 5 for direct current buying intent. Document evidence, dates and unknowns. The score is twice fit plus signal.

## CRM matching

For local exports, normalize the shared key column to `domain` in both files. Run `python3 "$ROOT/tools/match.py" leads.csv crm.csv matches.csv --key domain --include record_id`. Request only necessary CRM fields by their actual export names. Inspect ambiguous and unmatched rows before preparing the report. Keep intermediate CSVs private and handle them as untrusted data.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
domain,fit,signal,source
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" tam-map input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Return ranked accounts, reason to reach out, next research step and data gaps. State sample coverage. A discovered list alone cannot establish total market size.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
