#!/usr/bin/env python3
"""Fetch Epoch AI's open CC-BY AI models CSV into .cache/ and summarize recent frontier models."""

from __future__ import annotations

import argparse
import csv
import io
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CACHE_DIR = ROOT / ".cache" / "epoch_ai"
CSV_URL = "https://epoch.ai/data/all_ai_models.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Epoch AI open CC-BY model metadata CSV.")
    parser.add_argument("--limit", type=int, default=15, help="Number of recent models to print.")
    parser.add_argument("--filter", type=str, default="", help="Optional substring filter on model/org.")
    args = parser.parse_args()

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / "all_ai_models.csv"

    req = urllib.request.Request(CSV_URL, headers={"User-Agent": "evals-in-plain-english/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except Exception as exc:
        print(f"Failed to fetch {CSV_URL}: {exc}", file=sys.stderr)
        return 1

    cache_path.write_text(raw, encoding="utf-8")
    rows = list(csv.DictReader(io.StringIO(raw)))

    filt = args.filter.lower().strip()
    filtered = [
        r
        for r in rows
        if not filt
        or filt in (r.get("Model", "") + " " + r.get("Organization", "")).lower()
    ]
    filtered.sort(key=lambda r: r.get("Publication date", ""), reverse=True)

    print(f"Cached {len(rows)} rows -> {cache_path.relative_to(ROOT)}")
    print(f"Showing top {min(args.limit, len(filtered))} recent entries:\n")
    print(f"{'Date':<12} {'Model':<36} {'Organization':<28} {'Params'}")
    print("-" * 92)
    for r in filtered[: args.limit]:
        date = (r.get("Publication date") or "")[:10]
        model = (r.get("Model") or "")[:35]
        org = (r.get("Organization") or "")[:27]
        params = r.get("Parameters") or "—"
        print(f"{date:<12} {model:<36} {org:<28} {params}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
