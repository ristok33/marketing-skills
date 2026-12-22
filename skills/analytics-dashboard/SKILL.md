---
name: analytics-dashboard
description: "Build an offline filterable dashboard from GA4, PostHog, CRM or CSV measurements."
---

# Analytics Dashboard

Use the connected GA4 run_report with date and a dimension such as sessionSourceMedium. Use run_funnel_report for steps or PostHog insights for product events. Read HubSpot or Attio for pipeline metrics. Fall back to an authorized CSV.

Use YYYY-MM-DD and one additive measure per row. Keep metric names source-specific and label currency. The report sums within date, metric and segment. Precompute unique users, rates or snapshots at display grain and pass one row per group. Never sum overlapping audiences.

## Local processing

For a full GA4 run_report JSON response with date and one period, run `python3 "$ROOT/tools/ga4.py" response.json input.csv`. Request dimensions date and sessionSourceMedium with metrics sessions and keyEvents for a traffic breakdown. Verify pagination and totals.

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,metric,segment,value
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" analytics-dashboard input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Reconcile totals against each source, distinguish missing dates from zeroes and compare like-for-like periods. Deliver the HTML, definitions, coverage, anomalies and precise refresh instructions.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
