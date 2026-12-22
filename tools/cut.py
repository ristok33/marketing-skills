"""Render ordered video selections from an edit list. Requires ffmpeg and ffprobe."""

import argparse
import csv
import json
import math
import subprocess
import tempfile
from pathlib import Path


def cut(edl, output, vertical):
    width, height = (1080, 1920) if vertical else (1920, 1080)
    if output.exists():
        raise FileExistsError(output)
    with edl.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("Empty edit")
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        for i, row in enumerate(rows):
            path = (edl.parent / row["file"]).resolve(strict=True)
            a, b = float(row["start"]), float(row["end"])
            info = json.loads(
                subprocess.check_output(
                    [
                        "ffprobe",
                        "-v",
                        "error",
                        "-show_streams",
                        "-show_format",
                        "-of",
                        "json",
                        str(path),
                    ]
                )
            )
            if not 0 <= a < b <= float(
                info["format"]["duration"]
            ) + 0.001 or not math.isfinite(b):
                raise ValueError(f"Invalid range at selection {i + 1}")
            audio = any(s["codec_type"] == "audio" for s in info["streams"])
            cmd = ["ffmpeg", "-v", "error", "-nostdin", "-ss", str(a), "-i", str(path)]
            if not audio:
                cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            vf = f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p"
            subprocess.run(
                cmd
                + [
                    "-t",
                    str(b - a),
                    "-map",
                    "0:v:0",
                    "-map",
                    "0:a:0" if audio else "1:a:0",
                    "-vf",
                    vf,
                    "-c:v",
                    "libx264",
                    "-preset",
                    "veryfast",
                    "-crf",
                    "18",
                    "-af",
                    "apad",
                    "-ar",
                    "48000",
                    "-ac",
                    "2",
                    "-c:a",
                    "aac",
                    str(folder / f"{i}.mp4"),
                ],
                check=True,
            )
        manifest = folder / "cuts.txt"
        manifest.write_text("".join(f"file {i}.mp4\n" for i in range(len(rows))))
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-n",
                "-f",
                "concat",
                "-safe",
                "1",
                "-i",
                str(manifest),
                "-c",
                "copy",
                "-movflags",
                "+faststart",
                str(output),
            ],
            check=True,
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("edl", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--vertical", action="store_true")
    a = p.parse_args()
    cut(a.edl, a.output, a.vertical)
