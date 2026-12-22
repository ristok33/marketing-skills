---
name: ai-search
description: "Measure brand mentions and citations in observed AI answers over repeated buyer prompts."
---

# AI Search

Build a stable list of category, comparison and purchase prompts. Use user-provided transcripts or an available authorized engine. Save the actual answer, date, engine/model, evidence path and prompt. Duplicate each observation once per tracked brand. Exclude failures and list missing engines.

The report counts case-insensitive whole-brand mentions in answer text. Check aliases, ambiguous names, negations and quoted material manually. Record cited URL, domain, position and accuracy separately. Keep repeated samples, locales and browsing settings comparable.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
date,engine,prompt,brand,answer,source
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" ai-search input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Deliver per-engine mention shares with sample counts, citation gaps, factual corrections and a repeatable prompt file. A web search or simulated answer cannot stand in for another model's response.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
