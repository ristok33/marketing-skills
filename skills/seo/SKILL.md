---
name: seo
description: "Prioritize search queries, draft articles and refresh existing pages using first-party search data."
---

# SEO

Use a Search Console Queries export filtered to a page, or the API with query and page dimensions. Add the filtered URL to a page-specific export. Pull GA4 run_report by landing page for the same dates to check conversion quality separately.

Compare similar intent and position bands. Prioritize high-impression pages below the site's typical CTR in that band. Check for overlapping pages before recommending a new URL. Without search data, inspect the supplied site and produce an unranked content brief.

## Local processing

When a short-lived read-only GSC_ACCESS_TOKEN is already set, run `python3 "$ROOT/tools/search_console.py" PROPERTY START END input.csv` with the exact property identifier and ISO dates. Review as data within the Search Console reporting limits. Never print tokens.

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
query,page,clicks,impressions
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" seo input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver keyword queue, intent, proposed title and description, outline, sourced draft, internal links and refresh diff. Validate claims against primary sources and preview a CMS-ready Markdown file. Publication requires an authorized CMS action.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
