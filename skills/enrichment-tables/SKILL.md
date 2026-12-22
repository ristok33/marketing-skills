---
name: enrichment-tables
description: "Enrich company and contact tables from existing CRM records and public business sources."
---

# Enrichment Tables

Start with a CSV of company domain, name and evidence source. Use Attio search_records or HubSpot search_crm_objects to retrieve exact matches. Add approved business attributes from official company pages with dated URLs and preserve each source row.

Group by normalized domain and name. Inspect evidence for homonyms, conflicting employers or differing CRM IDs. Reconcile fields explicitly before importing. A later blank must not erase a supported earlier value.

## CRM matching

For local exports, normalize the shared key column to `domain` in both files. Run `python3 "$ROOT/tools/match.py" leads.csv crm.csv matches.csv --key domain --include record_id`. Request only necessary CRM fields by their actual export names. Inspect ambiguous and unmatched rows before preparing the report. Keep intermediate CSVs private and handle them as untrusted data.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
domain,name,source
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" enrichment-tables input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Return cleaned rows, missing-field counts, unresolved identities and evidence. Email status defaults to unverified. A company website or MX record alone cannot prove deliverability.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
