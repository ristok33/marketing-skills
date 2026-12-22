import csv
import io
import json
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from unittest.mock import patch

from tools import catalog, creative, cut, ga4, match, report, search_console


class Workflows(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_ga4(self):
        sample = {
            "dimensionHeaders": [{"name": "date"}],
            "metricHeaders": [{"name": "sessions"}],
            "rows": [
                {
                    "dimensionValues": [{"value": "20260402"}],
                    "metricValues": [{"value": "14"}],
                }
            ],
        }
        self.assertEqual(
            list(ga4.convert(sample)), [("2026-04-02", "GA4 sessions", "All", "14")]
        )
        with self.assertRaises(ValueError):
            list(ga4.convert({**sample, "rowCount": 20}))

    def test_crm_join(self):
        leads = [{"domain": "www.example.org"}, {"domain": "other.org"}, {"domain": ""}]
        crm = [
            {"domain": "example.org", "id": "a"},
            {"domain": "other.org", "id": "b"},
            {"domain": "other.org", "id": "c"},
            {"domain": "", "id": "d"},
        ]
        rows = list(match.match(leads, crm, "domain", ["id"]))
        self.assertEqual(
            [r["match_status"] for r in rows], ["matched", "ambiguous", "unmatched"]
        )
        self.assertEqual([r["crm_id"] for r in rows], ["a", "", ""])

    def test_inventory(self):
        self.assertEqual(
            catalog.inventory(), json.loads(Path("index.json").read_text())
        )
        self.assertEqual(len(catalog.inventory()["skills"]), 24)
        for skill in catalog.inventory()["skills"]:
            doc = (Path(skill["path"]) / "SKILL.md").read_text()
            self.assertNotIn("graphed", doc.lower())
            if skill["name"] in report.FIELDS:
                self.assertIn(report.FIELDS[skill["name"]].replace(" ", ","), doc)
        for file in [
            ".agents/plugins/marketplace.json",
            ".claude-plugin/marketplace.json",
        ]:
            self.assertEqual(
                [x["name"] for x in json.loads(Path(file).read_text())["plugins"]],
                ["marketing-skills"],
            )

    def test_all_reports(self):
        for skill, fields in report.FIELDS.items():
            with self.subTest(skill=skill):
                values = dict.fromkeys(fields.split(), "1")
                values.update(
                    {
                        k: v
                        for k, v in {
                            "date": "2026-04-03",
                            "domain": "https://www.example.org/x",
                            "profile": "https://example.org/a?tracking=1",
                            "answer": "1 example",
                        }.items()
                        if k in values
                    }
                )
                path = self.root / "input.csv"
                with path.open("w") as f:
                    writer = csv.DictWriter(f, fieldnames=values)
                    writer.writeheader()
                    writer.writerow(values)
                out = list(report.process(skill, list(report.read(path, skill))))
                report.render(skill, out, self.root / skill)
                self.assertTrue((self.root / skill / "report.html").exists())
                self.assertTrue((self.root / skill / "result.csv").exists())

    def test_suppression(self):
        rows = [
            {"contact": "A@b.com", "status": "eligible", "source": "a"},
            {"contact": "a@b.com", "status": "opted-out", "source": "b"},
        ]
        self.assertFalse(next(report.process("outbound", rows))["draft_allowed"])

    def test_weighting(self):
        rows = [
            {
                "date": "2026-01-02",
                "query": "q",
                "page": "a",
                "position": x,
                "impressions": n,
                "clicks": 1,
            }
            for x, n in [(1, 10), (5, 30)]
        ]
        row = next(report.process("ai-seo-tool", rows))
        self.assertEqual((row["position"], row["ctr"]), (4, 0.05))
        self.assertEqual(report.ratio(10, 0), "")

    def test_conflicts(self):
        rows = [
            {
                "date": "2026-01-02",
                "domain": "example.org",
                "field": "owner",
                "value": v,
            }
            for v in ["A", "B"]
        ]
        row = next(report.process("tam-database", rows))
        self.assertEqual(row["value"], "")
        self.assertTrue(row["review"])

    def test_mentions(self):
        rows = [
            {
                "date": "2026-01-02",
                "brand": "Example",
                "engine": "sample",
                "answer": v,
                "source": "file",
            }
            for v in ["EXAMPLE!", "examples"]
        ]
        self.assertEqual(next(report.process("ai-search", rows))["share"], 0.5)

    def test_escaped_exports(self):
        folder = self.root / "output"
        report.render("seo", [{"query": "=1+1<script>"}], folder)
        self.assertIn("'=1", (folder / "result.csv").read_text())
        self.assertNotIn("<script>", (folder / "report.html").read_text())
        with self.assertRaises(FileExistsError):
            report.render("seo", [{"query": "q"}], folder)

    def test_creative(self):
        csvpath = self.root / "ads.csv"
        csvpath.write_text(
            "brand,headline,detail,cta,image\nA & B,Hello,Detail,Read,\n"
        )
        creative.build(csvpath, self.root / "assets")
        self.assertEqual(
            ET.parse(self.root / "assets/ad-01.svg").getroot().attrib["width"], "1080"
        )

    @patch("tools.search_console.urlopen")
    def test_search_console(self, opener):
        opener.return_value = io.BytesIO(
            b'{"rows":[{"keys":["2026-04-10","test","url"],"clicks":2,"impressions":3,"position":1}]}'
        )
        d = date(2026, 4, 10)
        values = list(search_console.fetch("sc-domain:example.org", d, d, "mock"))
        self.assertEqual(values[0][-3:], [2, 3, 1])
        self.assertIn("sc-domain%3Aexample.org", opener.call_args.args[0].full_url)

    @unittest.skipUnless(
        shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg missing"
    )
    def test_media(self):
        for n in range(2):
            cmd = [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "color=blue:size=128x72:duration=1",
            ]
            if n:
                cmd += ["-f", "lavfi", "-i", "sine=duration=1"]
            subprocess.run(cmd + [str(self.root / f"{n}.mp4")], check=True)
        edit = self.root / "edl.csv"
        edit.write_text("file,start,end\n0.mp4,0,0.5\n1.mp4,0.1,0.6\n")
        output = self.root / "cut.mp4"
        cut.cut(edit, output, True)
        duration = float(
            subprocess.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "csv=p=0",
                    str(output),
                ]
            )
        )
        self.assertAlmostEqual(duration, 1, delta=0.1)


if __name__ == "__main__":
    unittest.main()
