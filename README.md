# Marketing skills for connected agents

24 workflows for search, advertising, creative production, CRM and sales. The agent uses your existing connections or files. Python handles repeatable calculations and builds local reports. No vendor router, hosted database or deployment account is required.

This branch replaces the hosted applications with smaller local workflows. The [original code and deployment kits](https://github.com/ristok33/marketing-skills/tree/a56bfe621b6c8652e7cdda9aef223885699cc899) remain available for reference. Review the coverage below before switching an existing deployment. No cloud data, schedules or credentials are migrated.

## Try it locally

Use Python 3.10+ and a full checkout. The report tools use the standard library. Run these commands from the repository root.

```sh
git clone --branch rk/independent-skills https://github.com/ristok33/marketing-skills.git
cd marketing-skills
python3 tools/link_skills.py
python3 tools/report.py seo examples/search.csv runs/example
```

Open `runs/example/report.html` in your browser. The example uses fictional data. Each run needs a fresh output directory so earlier results stay intact.

The link script creates project-only links in `.agents/skills` on macOS and Linux. It leaves existing skills intact. Open a new Codex session in the checkout, or point an agent directly to a skill's SKILL.md. Keep the checkout together so the agent can resolve shared tools. If moving to another project, use the whole plugin or link back to the original directories. Resolve symlinks before computing ROOT.

Try asking the agent to use `$seo` on `examples/search.csv` and explain which page should get a title experiment. For a live report, specify the authorized property, date range and success metric.

## What runs where

The agent reads available connectors in its session. The standalone programs do not inherit connector credentials. Missing connectors use supplied exports or a documented manual step. Availability, third-party fees and permissions depend on your accounts. No paid adapter runs in the background.

| Skill | Input and output | Coverage limit |
|---|---|---|
| [seo](skills/seo/SKILL.md) | Search Console and GA4 to keyword queue and article draft | CMS publication is separate |
| [ai-seo-tool](skills/ai-seo-tool/SKILL.md) | Daily search rows to weighted rankings and content gaps | No commercial backlink index |
| [ai-search](skills/ai-search/SKILL.md) | Actual engine answers to brand mention rates | Requires fresh observations |
| [ad-spy](skills/ad-spy/SKILL.md) | Public library observations to dated creative inventory | No recurring scraper |
| [google-ads](skills/google-ads/SKILL.md) | Search terms to CPA and spend review | No account mutations |
| [ai-ad-manager](skills/ai-ad-manager/SKILL.md) | Joined spend and CRM results to ROAS | Requires reliable attribution |
| [analytics-dashboard](skills/analytics-dashboard/SKILL.md) | GA4, PostHog or CRM metrics to searchable HTML | Snapshot per run |
| [ai-crm](skills/ai-crm/SKILL.md) | Attio or HubSpot plus Gmail and calendar evidence to proposed updates | No background sync |
| [tam-database](skills/tam-database/SKILL.md) | Domain ledger to current values and conflict history | Local files, no multi-user service |
| [tam-map](skills/tam-map/SKILL.md) | CRM and public company evidence to ranked prospects | No exhaustive company census |
| [enrich-linkedin-engagers](skills/enrich-linkedin-engagers/SKILL.md) | Profile export to CRM match list | No mailbox verification |
| [post-engagers](skills/post-engagers/SKILL.md) | Post snapshots to first and last observations | Requires permitted exports |
| [enrichment-tables](skills/enrichment-tables/SKILL.md) | Sourced business records to deduplicated evidence | No paid contact waterfall |
| [outbound](skills/outbound/SKILL.md) | Suppression list and CRM context to local drafts | No automatic sending |
| [ugc-studio](skills/ugc-studio/SKILL.md) | Scripts and presenters to batch manifest | Rendering requires media or a provider |
| [ugc-video](skills/ugc-video/SKILL.md) | Presenter clips or approved HeyGen renders to vertical cuts | Avatar generation may cost money |
| [ai-video-editor](skills/ai-video-editor/SKILL.md) | Timestamped edit list to MP4 with FFmpeg | Hard cuts, local review |
| [ai-story-shorts](skills/ai-story-shorts/SKILL.md) | Clips and aligned narration to captioned short | Needs footage and voice |
| [static-ads](skills/static-ads/SKILL.md) | Copy and optional image to SVG variations | New artwork requires a separate tool |
| [ai-ad-studio](skills/ai-ad-studio/SKILL.md) | Editable SVG layers and versioned assets | No hosted editor |
| [post-to-video](skills/post-to-video/SKILL.md) | Post to beat-timed editable video | Requires local Tesseract |
| [tesseract-motion](skills/tesseract-motion/SKILL.md) | Editable motion design and preview | Separate CLI and terms |
| [ai-marketing-agent](skills/ai-marketing-agent/SKILL.md) | Slack or supplied brief to a sourced draft | Runs during a session |
| [feedback](skills/feedback/SKILL.md) | Reproduction to redacted GitHub issue draft | Submission is separate |

## Data and media setup

- Each data skill lists the exact CSV header. Use ISO dates, decimal numbers and one currency per run. Ratios are fractions. Preserve raw files separately. Run `python3 tools/report.py --help` for supported reports.
- For Search Console, use an export or set a short-lived `GSC_ACCESS_TOKEN` with Google's read-only webmasters scope outside the repository. Run `python3 tools/search_console.py sc-domain:example.org 2026-04-01 2026-04-07 runs/search.csv` after creating the parent directory. [Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) returns top rows and may omit queries.
- For GA4, save the authorized report JSON and use `python3 tools/ga4.py response.json input.csv`. Use the resulting CSV with analytics-dashboard. Keep raw inputs as data files and avoid opening untrusted CSVs as spreadsheets.
- Video cuts require FFmpeg with libx264 and ffprobe. Story assembly also uses Pillow and NumPy. Word checks require local whisper.cpp and model weights. For motion graphics see the [pinned CLI guide](skills/tesseract-motion/references/installation.md) and [telemetry controls](skills/tesseract-motion/references/telemetry.md).
- Keep customer records and renders in private storage. The ignored runs directory is convenient for local work, but offers no encryption. HTML reports can include full customer evidence. Check before sharing.
- To refresh a report, collect a new export and rerun into a dated folder. For monitoring skills, append observations with their original dates first. No schedules are installed.

## Development

Run `python3 -m unittest discover -s tests -v`. See [authoring](AUTHORING.md) and the [MIT license](LICENSE).
