#!/usr/bin/env python3
"""Fetch Artificial Analysis REST API v2 language model scores, pricing, and speed into .cache/."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CACHE_DIR = ROOT / ".cache" / "artificial_analysis"
API_URL = "https://artificialanalysis.ai/api/v2/language/models"


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Artificial Analysis API v2 language models.")
    parser.add_argument("--limit", type=int, default=15, help="Number of top models to display.")
    args = parser.parse_args()

    api_key = os.environ.get("AA_API_KEY", "").strip()
    if not api_key:
        print(
            "AA_API_KEY environment variable is not set.\n"
            "Get a free API key at https://artificialanalysis.ai/docs and run:\n"
            "  AA_API_KEY=your_key .venv/bin/python scripts/sync/artificial_analysis.py",
            file=sys.stderr,
        )
        return 2

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / "language_models.json"

    req = urllib.request.Request(
        API_URL,
        headers={
            "x-api-key": api_key,
            "Accept": "application/json",
            "User-Agent": "evals-in-plain-english/0.1",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print(f"Failed to fetch {API_URL}: {exc}", file=sys.stderr)
        return 1

    cache_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    models = payload.get("data", payload) if isinstance(payload, dict) else payload
    print(f"Cached {len(models)} models -> {cache_path.relative_to(ROOT)}")

    def score_key(m: dict) -> float:
        evals = m.get("evaluations") or {}
        val = evals.get("artificial_analysis_intelligence_index")
        return float(val) if isinstance(val, (int, float)) else -1.0

    for m in sorted(models, key=score_key, reverse=True)[: args.limit]:
        name = m.get("name", m.get("slug", "unknown"))
        evals = m.get("evaluations") or {}
        idx = evals.get("artificial_analysis_intelligence_index", "—")
        pricing = m.get("pricing") or {}
        p_in = pricing.get("price_1m_input_tokens", "—")
        p_out = pricing.get("price_1m_output_tokens", "—")
        tps = m.get("median_output_tokens_per_second", "—")
        print(f"- {name}: AA Index={idx} | $/1M in/out={p_in}/{p_out} | tok/s={tps}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
