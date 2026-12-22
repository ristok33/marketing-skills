---
name: static-ads
description: "Create five original static ad concepts and render portrait assets from a product brief."
---

# Static Ads

Read the product page, authorized brand kit and supplied ad examples. Extract audience, pain, approved proof and CTA. Use ad-spy for observed patterns. Propose five distinct angles with short headlines and a reason to test each.

Create a CSV with brand,headline,detail,cta,image. Use a relative local PNG or JPEG path for artwork or leave image empty for a text layout. Keep brand under 26 characters, headline within three 15-character lines and CTA within 22 characters. Use built-in image generation for new art only when requested and available.

## Deliver

Run python3 "$ROOT/tools/creative.py" ads.csv new-assets. Review each SVG at 1080×1350 for clipping and legibility, customize colors and layout to the brief, export PNG with an available SVG renderer and deliver copy, sources and test hypotheses. No uploads.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
