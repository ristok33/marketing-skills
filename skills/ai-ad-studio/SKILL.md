---
name: ai-ad-studio
description: "Build and revise editable layered ads using supplied artwork, product copy and SVG."
---

# AI Ad Studio

Inspect the supplied assets and campaign goal. Lock the real product and approved claims. Plan hierarchy, crop and safe margins. Prepare a CSV with brand,headline,detail,cta,image. Use relative JPEG or PNG paths. A blank image uses the detail text instead.

Run python3 "$ROOT/tools/creative.py" ads.csv new-versions. Edit the SVG groups brand, headline, art or detail, and cta independently. Use a separate version directory for each iteration. For alternate sizes reflow the composition and check the rendered result.

## Deliver

Deliver editable SVGs, raster previews where supported and a version manifest recording the changed variable. Use actual licensed fonts and original brand assets. Review image embedding, line lengths and contrast at feed size.

## Operating limits

Use available read-only connectors or supplied files. Explain missing coverage. Keep private data outside Git. Obtain authorization before paid work, sending, publishing or changing external records.
Resolve symlinks first. Set ROOT to the repository two levels above this skill directory. If installed alone, locate the checkout or perform the documented steps manually and disclose skipped processing.
