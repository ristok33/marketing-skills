---
name: ad-spy
description: "Track competitor creatives, hooks and landing pages across public ad libraries."
---

# Ad Spy

Search Meta Ad Library, Google Ads Transparency Center and LinkedIn Ad Library via public pages or authorized exports. Match advertiser identity, country and time range. Record platform ID, observation date, evidence link and verbatim short hook. Use a stable local ID if none is shown.

Append observations to the prior input and rerun. Group ads by offer, opening, format and destination. Compare landing-page promises to creative claims and note first and last observations. Inaccessible ads stay unknown.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,platform,ad_id,advertiser,url,hook
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ad-spy input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver a competitor change log and three original test briefs for static-ads. Observation dates do not establish flight dates, budget, conversion rate or creative success.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
