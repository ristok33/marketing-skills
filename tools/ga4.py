"""Convert GA4 run_report JSON for a single period to analytics-dashboard rows."""

import argparse
import csv
import json
from datetime import datetime


def convert(data):
    def get(row, camel, snake):
        return row[camel] if camel in row else row[snake]

    dimensions = [d["name"] for d in get(data, "dimensionHeaders", "dimension_headers")]
    metrics = [m["name"] for m in get(data, "metricHeaders", "metric_headers")]
    if "date" not in dimensions or "dateRange" in dimensions:
        raise ValueError("Request one date range with the date dimension")
    rows = data["rows"]
    if not rows or int(data.get("rowCount", data.get("row_count", len(rows)))) != len(
        rows
    ):
        raise ValueError("Provide a complete nonempty report including every page")
    for row in rows:
        dims = dict(
            zip(
                dimensions,
                [x["value"] for x in get(row, "dimensionValues", "dimension_values")],
                strict=True,
            )
        )
        day = datetime.strptime(dims.pop("date"), "%Y%m%d").date().isoformat()
        segment = " / ".join(f"{k}={v}" for k, v in dims.items()) or "All"
        for metric, cell in zip(
            metrics, get(row, "metricValues", "metric_values"), strict=True
        ):
            yield day, "GA4 " + metric, segment, cell["value"]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input")
    p.add_argument("output")
    args = p.parse_args()
    with open(args.input, encoding="utf8") as f:
        rows = list(convert(json.load(f)))
    with open(args.output, "x", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "metric", "segment", "value"])
        writer.writerows(rows)
