---
name: google-ads
description: "Review Google Ads search terms, spend, CPA and proposed budget changes."
---

# Google Ads

Use the Google Ads search terms export for one currency, conversion definition and attribution window. Map cost to spend in currency units, remove total rows and keep campaign IDs distinct. Compare GA4 conversions separately to diagnose tracking gaps.

Sort zero-conversion terms by spend. Check conversion lag, intent, match type and sample size before suggesting negatives. Compare CPA to the user's target. Separate tests from proven campaigns and show the funding source for each proposed increase.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
campaign,term,spend,clicks,conversions
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" google-ads input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Return a review sheet with current and proposed settings, rationale, risk, rollback and review date. Never change bids or budgets during analysis. A blank CPA means no measured conversions.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
