"""Build editable portrait SVG ads from a CSV and optional local PNG/JPEG artwork."""

import argparse
import base64
import csv
import html
import textwrap
from pathlib import Path


def build(source, folder):
    with source.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("No ads")
    folder.mkdir(parents=True, exist_ok=False)
    for i, r in enumerate(rows, 1):
        art = ""
        if r.get("image"):
            file = source.parent / r["image"]
            mime = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg"}[file.suffix.lower()]
            data = base64.b64encode(file.read_bytes()).decode("ascii")
            art = f'<image id="art" x="72" y="520" width="936" height="570" preserveAspectRatio="xMidYMid meet" href="data:image/{mime};base64,{data}"/>'

        def label(name, y, size, limit, lines, color, r=r, i=i):
            chunks = textwrap.wrap(r[name], limit)
            if not 1 <= len(chunks) <= lines:
                raise ValueError(f"Check {name} length on ad {i}")
            return (
                f'<g id="{name}" fill="{color}" font-size="{size}">'
                + "".join(
                    f'<text x="84" y="{y + j * (size + 10)}">{html.escape(chunk)}</text>'
                    for j, chunk in enumerate(chunks)
                )
                + "</g>"
            )

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350" font-family="Helvetica,Arial,sans-serif" font-weight="bold">
        <rect width="1080" height="1350" fill="#102f32"/>
        {label("brand", 105, 36, 26, 1, "#b4f7bd")}
        {label("headline", 250, 84, 15, 3, "white")}
        {art or label("detail", 735, 52, 24, 4, "#e1f4ec")}
        <rect x="60" y="1155" width="960" height="120" rx="18" fill="#b4f7bd"/>
        {label("cta", 1230, 42, 22, 1, "#102f32")}</svg>"""
        (folder / f"ad-{i:02}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    build(a.csv, a.output)
