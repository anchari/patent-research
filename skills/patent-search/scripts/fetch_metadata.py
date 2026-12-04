"""
Fetch patent metadata for a list of USPTO application numbers.

Usage:
    python3 fetch_metadata.py app_numbers.txt
    python3 fetch_metadata.py app_numbers.txt --output metadata.json

Reads application numbers from a file (one per line) or stdin ("-").
Writes a JSON array to stdout or a file.
"""

from __future__ import annotations

import sys
import json
import time
import argparse

from odp_client import get_api_key, odp_get_json


def fetch_metadata(app_number: str, api_key: str) -> dict:
    url = f"https://api.uspto.gov/api/v1/patent/applications/{app_number}/meta-data"
    data = odp_get_json(url, api_key, timeout=15)
    items = data.get("patentFileWrapperDataBag", [])
    if not items:
        return {"applicationNumberText": app_number, "error": "no data"}
    item = items[0]
    meta = item.get("applicationMetaData", {})

    inventors = [
        inv.get("inventorNameText", "")
        for inv in meta.get("inventorBag", [])
    ]
    assignees = []
    for ab in item.get("assignmentBag", []):
        if isinstance(ab, dict):
            for a in ab.get("assigneeBag", []):
                if isinstance(a, dict):
                    name = a.get("assigneeNameText", "")
                    if name and name not in assignees:
                        assignees.append(name)

    return {
        "applicationNumberText": app_number,
        "patentNumber": meta.get("patentNumber", ""),
        "title": meta.get("inventionTitle", ""),
        "status": meta.get("applicationStatusDescriptionText", ""),
        "grantDate": meta.get("grantDate", ""),
        "filingDate": meta.get("filingDate", ""),
        "pubNumber": meta.get("earliestPublicationNumber", ""),
        "inventors": inventors,
        "assignees": assignees,
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch USPTO patent metadata by application number")
    parser.add_argument("input", help="File of application numbers (one per line), or - for stdin")
    parser.add_argument("api_key", nargs="?", default=None,
                        help="USPTO ODP API key (default: $USPTO_API_KEY, then USPTO_API_KEY in ./.env)")
    parser.add_argument("--output", help="Write JSON results to this file (default: stdout)")
    parser.add_argument("--delay", type=float, default=0.1,
                        help="Extra seconds between requests (default: 0.1), added on top of the "
                             "fixed ODP minimum spacing enforced by odp_client")
    args = parser.parse_args()
    args.api_key = get_api_key(args.api_key)

    if args.input == "-":
        app_numbers = [line.strip() for line in sys.stdin if line.strip()]
    else:
        with open(args.input) as f:
            app_numbers = [line.strip() for line in f if line.strip()]

    results = []
    for i, app_num in enumerate(app_numbers):
        try:
            result = fetch_metadata(app_num, args.api_key)
        except Exception as e:
            result = {"applicationNumberText": app_num, "error": str(e)}
        results.append(result)

        patent_num = result.get("patentNumber", "")
        label = f"US{patent_num}" if patent_num else "(no patent)"
        print(f"  [{i+1}/{len(app_numbers)}] {app_num} → {label}  {result.get('status','')[:30]}", file=sys.stderr)

        if args.delay:
            time.sleep(args.delay)

    output = json.dumps(results, indent=2)
    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        errors = sum(1 for r in results if "error" in r)
        patented = sum(1 for r in results if r.get("patentNumber"))
        print(f"\n{patented} issued patents, {errors} errors. Written to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
