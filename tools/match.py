"""Join permitted lead and CRM CSVs using exact keys, without guessing identities."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit


def key(value, kind):
    value = value.strip().casefold()
    if not value:
        return ""
    if kind == "domain":
        return (
            (urlsplit(value if "://" in value else "//" + value).hostname or "")
            .removeprefix("www.")
            .rstrip(".")
        )
    if kind == "profile":
        return value.split("?")[0].split("#")[0].rstrip("/")
    return value


def load(path, field):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        if field not in columns or len(columns) != len(set(columns)):
            raise ValueError(f"Provide unique columns including {field}")
        rows = list(reader)
        if any(None in r or None in r.values() for r in rows):
            raise ValueError("Malformed export")
        return columns, rows


def match(leads, crm, field, include):
    index = defaultdict(list)
    for record in crm:
        k = key(record[field], field)
        if k:
            index[k].append(record)
    for lead in leads:
        hits = index[key(lead[field], field)]
        state = (
            "unmatched" if not hits else "matched" if len(hits) == 1 else "ambiguous"
        )
        yield {
            **lead,
            "match_status": state,
            **{"crm_" + k: hits[0][k] if len(hits) == 1 else "" for k in include},
        }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("leads", type=Path)
    p.add_argument("crm", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--key", choices=["profile", "email", "domain"], required=True)
    p.add_argument("--include", nargs="+", required=True)
    a = p.parse_args()
    fields, leads = load(a.leads, a.key)
    headers, crm = load(a.crm, a.key)
    out = [*fields, "match_status", *["crm_" + col for col in a.include]]
    if len(set(out)) != len(out) or not set(a.include) <= set(headers):
        p.error("Check requested CRM columns and output column conflicts")
    with a.output.open("x", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out)
        writer.writeheader()
        writer.writerows(match(leads, crm, a.key, a.include))
