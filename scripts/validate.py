#!/usr/bin/env python3
"""Validate all YAML data files against JSON Schemas and verify cross-file ID integrity."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = ROOT / "schemas"
DATA_DIR = ROOT / "data"


def load_schema(name: str) -> Draft202012Validator:
    schema = json.loads((SCHEMAS_DIR / name).read_text(encoding="utf-8"))
    return Draft202012Validator(schema)


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(ROOT)} did not parse to a YAML mapping")
    return data


def validate_collection(
    directory: Path,
    validator: Draft202012Validator,
    errors: list[str],
    recursive: bool = False,
) -> dict[str, dict]:
    items: dict[str, dict] = {}
    if not directory.exists():
        return items
    paths = sorted(directory.rglob("*.yaml") if recursive else directory.glob("*.yaml"))
    for path in paths:
        rel = path.relative_to(ROOT)
        try:
            doc = load_yaml(path)
        except Exception as exc:
            errors.append(f"[PARSE] {rel}: {exc}")
            continue
        for err in sorted(validator.iter_errors(doc), key=lambda e: list(e.path)):
            loc = ".".join(str(p) for p in err.path) or "<root>"
            errors.append(f"[SCHEMA] {rel} @ {loc}: {err.message}")
        doc_id = doc.get("id")
        if doc_id:
            if path.stem != doc_id:
                errors.append(f"[FILENAME] {rel}: filename stem '{path.stem}' != id '{doc_id}'")
            if doc_id in items:
                errors.append(f"[DUPLICATE] {rel}: duplicate id '{doc_id}'")
            items[doc_id] = doc
    return items


def main() -> int:
    errors: list[str] = []

    source_val = load_schema("source.schema.json")
    category_val = load_schema("category.schema.json")
    benchmark_val = load_schema("benchmark.schema.json")
    use_case_val = load_schema("use-case.schema.json")
    model_val = load_schema("model-snapshot.schema.json")

    sources = validate_collection(DATA_DIR / "sources", source_val, errors)
    benchmarks = validate_collection(DATA_DIR / "benchmarks", benchmark_val, errors)
    use_cases = validate_collection(DATA_DIR / "use-cases", use_case_val, errors)
    models = validate_collection(DATA_DIR / "models", model_val, errors, recursive=True)

    categories: dict[str, dict] = {}
    cat_path = DATA_DIR / "categories" / "categories.yaml"
    if cat_path.exists():
        cat_doc = load_yaml(cat_path)
        for err in sorted(category_val.iter_errors(cat_doc), key=lambda e: list(e.path)):
            loc = ".".join(str(p) for p in err.path) or "<root>"
            errors.append(f"[SCHEMA] {cat_path.relative_to(ROOT)} @ {loc}: {err.message}")
        for cat in cat_doc.get("categories", []):
            cid = cat["id"]
            if cid in categories:
                errors.append(f"[DUPLICATE] categories.yaml: duplicate id '{cid}'")
            categories[cid] = cat
    else:
        errors.append("[MISSING] data/categories/categories.yaml does not exist")

    # Cross-file referential integrity checks
    for bid, bm in benchmarks.items():
        if bm.get("source_id") not in sources:
            errors.append(f"[REF] benchmark '{bid}': unknown source_id '{bm.get('source_id')}'")
        for hub in bm.get("tracked_by_hubs", []):
            if hub not in sources:
                errors.append(f"[REF] benchmark '{bid}': unknown tracked_by_hub '{hub}'")
        for cid in bm.get("category_ids", []):
            if cid not in categories:
                errors.append(f"[REF] benchmark '{bid}': unknown category_id '{cid}'")
        for ref_field in ("pair_with", "replaces_legacy", "replaced_by"):
            for target_bid in bm.get(ref_field, []):
                if target_bid not in benchmarks:
                    errors.append(
                        f"[REF] benchmark '{bid}': unknown {ref_field} benchmark_id '{target_bid}'"
                    )

    for uid, uc in use_cases.items():
        for cid in uc.get("category_ids", []):
            if cid not in categories:
                errors.append(f"[REF] use_case '{uid}': unknown category_id '{cid}'")
        bms = uc.get("benchmarks", {})
        for bucket in ("primary", "secondary", "ignore"):
            for entry in bms.get(bucket, []):
                bid = entry["benchmark_id"]
                if bid not in benchmarks:
                    errors.append(
                        f"[REF] use_case '{uid}': unknown benchmarks.{bucket} id '{bid}'"
                    )

    for mid, model in models.items():
        for score in model.get("scores", []):
            if score["benchmark_id"] not in benchmarks:
                errors.append(f"[REF] model '{mid}': unknown benchmark_id '{score['benchmark_id']}'")
            if score["source_id"] not in sources:
                errors.append(f"[REF] model '{mid}': unknown source_id '{score['source_id']}'")
        placement = model.get("use_case_placement", {})
        for bucket in ("excels_at", "weak_or_avoid_for"):
            for entry in placement.get(bucket, []):
                if entry["use_case_id"] not in use_cases:
                    errors.append(
                        f"[REF] model '{mid}': unknown use_case_id '{entry['use_case_id']}'"
                    )

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    active_bms = sum(1 for b in benchmarks.values() if b["quality_signals"]["status"] in ("active", "approaching_ceiling"))
    retired_bms = len(benchmarks) - active_bms
    print(
        f"VALIDATION PASSED: {len(sources)} sources, {len(categories)} categories, "
        f"{len(benchmarks)} benchmarks ({active_bms} active, {retired_bms} saturated/retired), "
        f"{len(use_cases)} use cases, {len(models)} model snapshots."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
