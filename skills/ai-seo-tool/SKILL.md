---
name: ai-seo-tool
description: "Track site rankings, keyword gaps and changes by date with Search Console and observed competitor pages."
---

# AI SEO Tool

Use Search Console rows grouped by date, query and page. Record country, device and search type. Keep filters fixed across windows. Use absolute URLs and decimal positions. Import daily rows through the API or date-filtered exports.

Compare impression-weighted positions and click deltas for matching page/query pairs. Flag newly observed and missing queries separately. Inspect competitor pages and search results for intent, structure and cited links. Log the observation date, locale and URLs.

## Local processing

When a short-lived read-only GSC_ACCESS_TOKEN is already set, run `python3 "$ROOT/tools/search_console.py" PROPERTY START END input.csv` with the exact property identifier and ISO dates. Review as data within the Search Console reporting limits. Never print tokens.

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,query,page,clicks,impressions,position
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ai-seo-tool input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver a rank history, a page-by-page gap list and a prioritized experiment. Search Console measures owned properties. Competitor volumes, backlink counts and precise competitor rank histories require additional data. Do not invent them.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
