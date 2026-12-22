---
name: ai-ad-manager
description: "Reconcile Meta and Google campaign costs with sales pipeline and revenue."
---

# AI Ad Manager

Combine platform exports with HubSpot query_crm_data or Attio list_records. Match on campaign ID or documented UTMs, deduplicate deal IDs, aggregate deals first, then join spend once per campaign. Keep unmatched records in a reconciliation file.

Use one currency and attribution window. Count closed-won revenue separately from open pipeline and document the attribution model. If revenue is missing, use the spend-only google-ads workflow for search terms or return a partial analysis without ROAS.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
channel,campaign,spend,conversions,deals,revenue
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ai-ad-manager input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Compare CPA and ROAS to targets, identify tracking issues and creative fatigue, and prepare an approval sheet. Review placements, audience, destination, conversion event, exclusions and daily limits before any authorized launch.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
