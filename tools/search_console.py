"""Read daily search observations for an authorized property using a short-lived access token."""

import argparse
import csv
import json
import os
from datetime import date
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch(site, start, end, token):
    if start > end:
        raise ValueError("Start date is after end date")
    url = (
        "https://www.googleapis.com/webmasters/v3/sites/"
        + quote(site, safe="")
        + "/searchAnalytics/query"
    )
    offset = 0
    while True:
        params = {
            "startDate": start.isoformat(),
            "endDate": end.isoformat(),
            "dimensions": ["date", "query", "page"],
            "rowLimit": 25000,
            "startRow": offset,
        }
        req = Request(
            url,
            data=json.dumps(params).encode(),
            headers={
                "Authorization": "Bearer " + token,
                "Content-Type": "application/json",
            },
        )
        with urlopen(req, timeout=60) as response:
            rows = json.load(response).get("rows", [])
        for r in rows:
            yield [*r["keys"], r["clicks"], r["impressions"], r["position"]]
        if len(rows) < params["rowLimit"]:
            return
        offset += len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("property")
    parser.add_argument("start", type=date.fromisoformat)
    parser.add_argument("end", type=date.fromisoformat)
    parser.add_argument("output")
    args = parser.parse_args()
    token = os.environ.get("GSC_ACCESS_TOKEN")
    if not token:
        parser.error(
            "Set GSC_ACCESS_TOKEN in the environment or use an export instead."
        )
    records = list(fetch(args.property, args.start, args.end, token))
    if not records:
        parser.error("No rows returned for this interval")
    with open(args.output, "x", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "query", "page", "clicks", "impressions", "position"])
        writer.writerows(records)
