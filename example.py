"""Offline demo by default. Use --live to call Apify once."""
import argparse
import csv
import json
import os
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import URLError

ROOT = Path(__file__).resolve().parent
API = "https://api.apify.com/v2/acts/obliging_marshland~media-batch/run-sync-get-dataset-items?maxTotalChargeUsd=0.05"


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None  # Never forward credentials.


def load(live):
    if not live:
        return json.loads((ROOT / "sample.json").read_text())
    token = os.getenv("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN in your environment to use --live.")
    body = (ROOT / "input.json").read_bytes()
    json.loads(body)
    request = Request(API, data=body, headers={"Authorization": "Bearer " + token,
                                              "Content-Type": "application/json"})
    try:
        with build_opener(Direct).open(request, timeout=310) as response:
            return json.load(response)
    except (URLError, TimeoutError, ValueError, OSError) as exc:
        raise SystemExit(f"Request failed ({getattr(exc, 'code', 'network or format')}). Check Apify runs before retrying.") from None


FIELDS = ['file', 'mime', 'KiB', 'url']


def report(rows):
    return [dict(r, KiB=round(r["bytes"] / 1024, 1)) for r in rows]


def safe(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Use your own Apify credits")
    rows = report(load(parser.parse_args().live))
    output = Path("report.csv")
    with output.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({k: safe(r.get(k, "")) for k in FIELDS} for r in rows)
    print(f"{len(rows)} rows written to {output}")
