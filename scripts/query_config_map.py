#!/usr/bin/env python3
"""Search the curated Config Compare map without external dependencies."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Search SAP FI config map")
    parser.add_argument("--query", required=True)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    path = Path(__file__).resolve().parents[1] / "config-map.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    query = args.query.casefold()
    matches = [
        item for item in data["entries"]
        if query in json.dumps(item, ensure_ascii=False).casefold()
    ]
    if args.as_json:
        print(json.dumps(matches, ensure_ascii=False, indent=2))
    elif not matches:
        print(f"No match for '{args.query}'. Try a T-code or key such as OBYC, F110, CKMLCP.")
    else:
        for item in matches:
            print(f'{item["id"]}: {item["topic"]} -> {item["reference"]}')
            print(f'  {item["url"]}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
