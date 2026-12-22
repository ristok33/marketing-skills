---
name: ugc-studio
description: "Plan batches of vertical creator videos and track scripts, presenters and takes."
---

# UGC Studio

Read prompts/product.md, prompts/insights.md and prompts/scripts.md as writing aids. Extract supported claims and real customer language from supplied sources. Reject fabricated testimonials. Write variants that change one hook, proof point or CTA at a time.

Create one row per planned script and authorized presenter combination with optional campaign and variant IDs. Review the duration estimates at 150 words per minute. Save the resulting manifest before rendering.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
script,presenter
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ugc-studio input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Use ugc-video for approved takes, with supplied recordings first. Track job ID, actual cost, file, QA status and retry reason separately. Check existing IDs before retrying. No bulk paid jobs by default.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
