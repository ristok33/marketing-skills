"""Offline processors for agent-normalized marketing exports. Python 3.10+."""

import argparse
import csv
import html
import json
import math
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = {
    "seo": "query page clicks impressions",
    "ai-seo-tool": "date query page clicks impressions position",
    "ai-search": "date engine prompt brand answer source",
    "ad-spy": "date platform ad_id advertiser url hook",
    "google-ads": "campaign term spend clicks conversions",
    "ai-ad-manager": "channel campaign spend conversions deals revenue",
    "analytics-dashboard": "date metric segment value",
    "ai-crm": "date record_id source field value",
    "tam-database": "date domain source field value",
    "tam-map": "domain fit signal source",
    "enrich-linkedin-engagers": "profile name company source",
    "post-engagers": "date post profile action",
    "enrichment-tables": "domain name source",
    "outbound": "contact status source",
    "ugc-studio": "script presenter",
}


def read(path, skill):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = FIELDS[skill].split()
        headers = reader.fieldnames or []
        if not set(required) <= set(headers) or len(set(headers)) != len(headers):
            raise ValueError(f"Expected unique columns including {required}")
        for line, row in enumerate(reader, 2):
            if None in row or None in row.values():
                raise ValueError(f"Inconsistent column count at row {line}")
            r = {k: v.strip() for k, v in row.items()}
            if any(not r[k] for k in required if k not in ("company", "hook")):
                raise ValueError(f"Missing value at row {line}")
            if "date" in required:
                r["date"] = date.fromisoformat(r["date"]).isoformat()
            for k in set(required) & {
                "clicks",
                "impressions",
                "position",
                "spend",
                "conversions",
                "revenue",
                "deals",
                "fit",
                "signal",
            }:
                v = float(r[k])
                if not math.isfinite(v) or v < 0:
                    raise ValueError(f"Invalid {k} at row {line}")
                r[k] = v
            if "domain" in required:
                host = urlsplit(
                    r["domain"] if "://" in r["domain"] else "//" + r["domain"]
                ).hostname
                if not host or "." not in host or re.search(r"\s", host):
                    raise ValueError(f"Invalid domain at row {line}")
                r["domain"] = host.lower().removeprefix("www.").rstrip(".")
            yield r


def ratio(a, b):
    return round(a / b, 5) if b else ""


def grouped(rows, keys):
    groups = defaultdict(list)
    for r in rows:
        groups[tuple(r[k] for k in keys.split())].append(r)
    return groups.values()


def process(skill, rows):
    if skill in ("ai-crm", "tam-database"):
        key = "domain" if skill == "tam-database" else "record_id"
        for history in grouped(rows, key + " field"):
            latest = max(history, key=lambda r: r["date"])
            conflict = (
                len({r["value"] for r in history if r["date"] == latest["date"]}) > 1
            )
            yield {
                **latest,
                "value": "" if conflict else latest["value"],
                "review": conflict,
                "history": json.dumps(history, ensure_ascii=False),
            }
    elif skill in (
        "seo",
        "ai-seo-tool",
        "google-ads",
        "ai-ad-manager",
        "analytics-dashboard",
        "ai-search",
    ):
        keys = {
            "seo": "query page",
            "ai-seo-tool": "date query page",
            "google-ads": "campaign term",
            "ai-ad-manager": "channel campaign",
            "analytics-dashboard": "date metric segment",
            "ai-search": "date engine brand",
        }[skill]
        for group in grouped(rows, keys):
            out = {k: group[0][k] for k in keys.split()}

            def total(k, group=group):
                return round(math.fsum(r[k] for r in group), 8)

            if skill in ("seo", "ai-seo-tool"):
                n = total("impressions")
                out.update(
                    clicks=total("clicks"), impressions=n, ctr=ratio(total("clicks"), n)
                )
                if skill == "ai-seo-tool":
                    out["position"] = ratio(
                        sum(r["position"] * r["impressions"] for r in group), n
                    )
            elif skill == "ai-search":
                pattern = re.compile(
                    r"(?<!\w)" + re.escape(out["brand"]) + r"(?!\w)", re.IGNORECASE
                )
                hits = [r for r in group if pattern.search(r["answer"])]
                out.update(
                    samples=len(group),
                    mentions=len(hits),
                    share=ratio(len(hits), len(group)),
                    sources=json.dumps([r["source"] for r in group]),
                )
            elif skill == "analytics-dashboard":
                values = [float(r["value"]) for r in group]
                if not all(map(math.isfinite, values)):
                    raise ValueError("Non-finite metric")
                out["value"] = math.fsum(values)
            else:
                cost, conv = total("spend"), total("conversions")
                out.update(spend=cost, conversions=conv, cpa=ratio(cost, conv))
                if skill == "google-ads":
                    out.update(
                        clicks=total("clicks"),
                        cpc=ratio(cost, total("clicks")),
                        review="review spend" if cost and not conv else "inspect",
                    )
                else:
                    out.update(
                        deals=total("deals"),
                        revenue=total("revenue"),
                        roas=ratio(total("revenue"), cost),
                    )
            yield out
    elif skill == "outbound":
        for r in rows:
            r["contact"] = r["contact"].casefold()
        for group in grouped(rows, "contact"):
            eligible = all(r["status"].lower() == "eligible" for r in group)
            yield {
                **group[0],
                "status": "eligible" if eligible else "hold",
                "draft_allowed": eligible,
                "sources": json.dumps([r["source"] for r in group]),
            }
    elif skill == "tam-map":
        for r in rows:
            if max(r["fit"], r["signal"]) > 5:
                raise ValueError("Fit and signal must be 0–5")
        for r in sorted(rows, key=lambda x: 2 * x["fit"] + x["signal"], reverse=True):
            yield {**r, "score": 2 * r["fit"] + r["signal"]}
    elif skill == "ugc-studio":
        for i, r in enumerate(rows, 1):
            yield {
                **r,
                "job": f"take-{i:03}",
                "seconds_estimate": round(len(r["script"].split()) / 2.5),
                "state": "planned",
            }
    else:
        key = {
            "post-engagers": "post profile action",
            "ad-spy": "platform ad_id",
            "enrich-linkedin-engagers": "profile",
            "enrichment-tables": "domain name",
        }[skill]
        for r in rows:
            if "profile" in key:
                r["profile"] = r["profile"].split("?")[0].rstrip("/")
        for group in grouped(rows, key):
            group.sort(key=lambda r: r.get("date", ""))
            out = {**group[-1], "observations": len(group)}
            if skill in ("ad-spy", "post-engagers"):
                out.update(first_seen=group[0]["date"], last_seen=group[-1]["date"])
            else:
                out.update(
                    email_status="unverified",
                    evidence=json.dumps(group, ensure_ascii=False),
                )
            yield out


def render(skill, data, directory):
    if not data:
        raise ValueError("No observations, check the export and time range")
    directory.mkdir(parents=True, exist_ok=False)
    with (directory / "result.csv").open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0])

        def safe(x):
            return (
                "'" + x
                if isinstance(x, str) and x.lstrip().startswith(("=", "+", "-", "@"))
                else x
            )

        writer.writerow({k: safe(k) for k in data[0]})
        writer.writerows({k: safe(v) for k, v in row.items()} for row in data)

    def tr(values, tag):
        return (
            "<tr>"
            + "".join(f"<{tag}>{html.escape(str(v))}</{tag}>" for v in values)
            + "</tr>"
        )

    body = "".join(tr(row.values(), "td") for row in data)
    (directory / "report.html").write_text(
        f"""<!doctype html><meta charset="utf-8">
<title>{skill}</title><style>body{{font:16px system-ui;margin:4%;color:#123434}}
table{{border-collapse:collapse;width:100%}}td,th{{text-align:left;padding:12px;border-bottom:1px solid #dedede;max-width:38em;overflow-wrap:anywhere}}
th{{background:#154749;color:white;position:sticky;top:0}}tr:nth-child(even){{background:#eef6f5}}
input{{padding:10px;margin-bottom:16px;width:50%}}</style>
<h1>{skill.replace("-", " ").title()}</h1><p>{len(data)} rows · Ratios use decimals · Blank ratios have no denominator</p>
<input type="search" aria-label="Filter results" placeholder="Filter results" oninput="for(const row of document.querySelectorAll('tbody tr')) row.hidden=!row.textContent.toLowerCase().includes(this.value.toLowerCase())">
<table><thead>{tr(data[0], "th")}</thead><tbody>{body}</tbody></table>""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=FIELDS)
    parser.add_argument("csv")
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    render(
        args.skill,
        list(process(args.skill, list(read(args.csv, args.skill)))),
        args.new_directory,
    )
