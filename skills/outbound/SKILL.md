---
name: outbound
description: "Draft prospect sequences and replies using CRM eligibility, Gmail context and suppression lists."
---

# Outbound

Read the requested campaign in Attio or HubSpot. Check recent Gmail threads, existing customers, previous replies, bounces and opt-outs. Use one canonical contact key across sources. Mark eligible only with documented eligibility. Include each suppression as a separate status row.

Run the report before drafting. Any status other than eligible blocks that contact across duplicates. Recheck ambiguous aliases. Build a playbook with audience, trigger, substantiated value proposition, proof, CTA and stop conditions.

## Local processing

Prepare a UTF-8 CSV with this header. Quote fields containing commas or newlines.

```csv
contact,status,source
```

Use a new private run directory. Run `python3 "$ROOT/tools/report.py" outbound input.csv results` and inspect `results/result.csv` and `results/report.html`. Use ISO dates and plain decimal numbers. Retain the raw evidence separately.

## Deliver

Return local drafts and an exception queue. For inbound replies classify intent and suggest a response. Recheck suppression immediately before an explicitly authorized send. Do not auto-enroll leads.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
