#!/usr/bin/env python3
"""Scaffold a new schema-valid ModelIntakeSnapshot YAML file under data/models/YYYY-MM/."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "data" / "models"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new Model Intake Snapshot YAML card.")
    parser.add_argument("--id", required=True, help="Kebab-case slug, e.g. gpt-6-4-turbo")
    parser.add_argument("--name", required=True, help="Display name, e.g. 'GPT-6.4 Turbo'")
    parser.add_argument("--provider", required=True, help="Provider name, e.g. 'OpenAI'")
    parser.add_argument("--release-date", default=date.today().isoformat(), help="YYYY-MM-DD")
    parser.add_argument("--open-weights", action="store_true", help="Mark as open-weights model")
    args = parser.parse_args()

    ym = args.release_date[:7]
    target_dir = MODELS_DIR / ym
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / f"{args.id}.yaml"
    if out_path.exists():
        raise SystemExit(f"Already exists: {out_path.relative_to(ROOT)}")

    doc = {
        "id": args.id,
        "display_name": args.name,
        "provider": args.provider,
        "release_date": args.release_date,
        "intake_date": date.today().isoformat(),
        "verification_status": "day0_self_reported",
        "practical_profile": {
            "open_weights": {
                "available": bool(args.open_weights),
                "license": "apache_2" if args.open_weights else "proprietary",
                "params_total_b": None,
                "params_active_b": None,
                "local_hardware_tier": "single_gpu_24gb" if args.open_weights else "cloud_only",
            },
            "cost": {
                "input_per_1m_usd": None,
                "output_per_1m_usd": None,
                "cached_input_per_1m_usd": None,
                "cost_per_task_tier": "medium",
            },
            "speed": {
                "tokens_per_sec": None,
                "ttft_seconds": None,
                "reasoning_wait_profile": "configurable",
            },
            "effective_context": {
                "advertised_tokens": 128000,
                "reliable_recall_tier": "unknown",
                "notes": "Pending MRCR v2 / AA-Briefcase verification.",
            },
            "reliability_and_hallucination": {
                "hallucination_tier": "unknown",
                "consistency_notes": "Pending AA-Omniscience / TAU-bench verification.",
            },
        },
        "scores": [],
        "use_case_placement": {
            "excels_at": [],
            "weak_or_avoid_for": [],
            "summary_verdict": "Day 0 provisional intake — awaiting independent Tier 1/2 verification.",
        },
    }

    out_path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=100), encoding="utf-8")
    print(f"Created {out_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
