# Evals in Plain English

> **Live Web Explorer:** **[elyager.com/evals](https://elyager.com/evals/)**
>
> A practical decoder ring for AI benchmarks — translating scores into plain English, mapping real-world use cases to the evals that actually matter, and giving builders a repeatable way to evaluate and place every new AI model.

![Evals in Plain English — Interactive Web Explorer](assets/screenshot-explorer.png)

## Why This Exists

Every time a new AI model launches, announcement blogs flood the internet with bar charts: *FrontierCode 2.0*, *Terminal-Bench 4.1*, *HLE-Diamond*, *TAU-bench*, *DesignArena*, *MRCR v2*, *AA-Briefcase*, *MaxxBench*…

Most builders don't care about benchmark acronyms. They want answers to two practical questions:

1. **For a specific job** (e.g., *refactoring a large repo*, *running CLI/DevOps tasks*, *building an interactive 3D Three.js scene*, *generating native 3D meshes*, *analyzing dense PDFs*, *building a real-time voice agent*), **which evals actually predict real-world quality — and which model should I shortlist?**
2. **When a new model drops**, **which benchmarks matter, what marketing traps should I ignore, and where does this model actually fit?**

**Evals in Plain English** answers both with a schema-validated YAML knowledge base that compiles directly into readable Markdown handbooks and a zero-dependency static web explorer.

---

## What's Inside

| Asset | Count | Description |
| :--- | :---: | :--- |
| **Capability Categories** | **15** | 11 LLM & Agent categories + 4 Standalone Generative Media & Native 3D categories ([categories.yaml](data/categories/categories.yaml)). |
| **Plain-English Benchmarks** | **58** | 50 active benchmarks + 8 saturated/retired "Don't Be Fooled" benchmarks ([benchmarks-cheat-sheet.md](guides/benchmarks-cheat-sheet.md), [retired-evals.md](guides/retired-evals.md)). |
| **Builder Use Cases** | **24** | 18 LLM/Agent + 6 Image/Video/Audio/Native 3D use cases mapped to Primary/Secondary/Ignore evals and 5 practical dimensions ([use-case-playbook.md](guides/use-case-playbook.md)). |
| **Dec 2026 Model Cohort** | **22** | 8 LLMs (5 proprietary + 3 open-weights/local) + 14 standalone Image, Video, STT/TTS/Voice, and Native 3D/World models ([model-intake-cards.md](guides/model-intake-cards.md), [use-case-recommendations.md](guides/use-case-recommendations.md)). |
| **Verified Sources** | **25** | Tier 1 independent hubs (Artificial Analysis, Epoch AI, Arena, LiveBench, Scale SEAL, Vals AI, Slopalytics) + Tier 2 specialists ([sources-directory.md](guides/sources-directory.md)). |

---

## Start Here — Generated Guides

All guides in `guides/` are auto-generated from validated YAML in `data/`:

- **[Interactive Web Explorer](https://elyager.com/evals/)** — Search & filter all 24 use cases, 58 benchmarks, 22 Dec 2026 models, and the 9-point marketing red-flag checklist.
- **[Use-Case Recommendations (Dec 2026)](guides/use-case-recommendations.md)** — Best-in-Class, Strong Value, and Open-Weights picks across all 24 use cases.
- **[Model Intake Cards (Dec 2026)](guides/model-intake-cards.md)** — Structured cards across all 5 practical dimensions (reliability/hallucination, cost, speed, open-weights/local, effective context).
- **[Benchmarks Cheat Sheet](guides/benchmarks-cheat-sheet.md)** — 60-second plain-English explainers, grading methods, contamination risk, and caveats.
- **[Use-Case Playbook](guides/use-case-playbook.md)** — Which evals to check first, which traps to ignore, and selection rules per job.
- **[Retired & Saturated Evals](guides/retired-evals.md)** — Why `SWE-bench Verified`, `DeepSWE`, `MMLU`, `HumanEval`, `GSM8K`, and `1-Needle NIAH` lost signal — and what replaces them.
- **[Sources Directory](guides/sources-directory.md)** — Tiered list of all 25 hubs, arenas, APIs, and open CSVs.

---

## Architecture & Core Principles

1. **Plain English first, rigor underneath.** Every benchmark explains *what the model actually does* and *what a high score feels like in daily work* — while calling out contamination, harness/scaffolding sensitivity, half-life decay, and effort-setting inflation.
2. **Evergreen taxonomy, decoupled live scores.** What *Terminal-Bench* measures changes slowly; who sits at `#1` changes every few weeks. The evergreen guide (`data/benchmarks/`, `data/use-cases/`) is strictly separated from point-in-time model snapshots (`data/models/YYYY-MM/`).
3. **Structured YAML as the single source of truth.** JSON Schemas in `schemas/` validate every entity and cross-file ID reference before generating `guides/` and `dist/`.
4. **Benchmarks shortlist; your own prompts decide.** Use hubs to narrow 20+ models to 2–3 finalists, then test finalists blindly on your own saved failure traces ([05-model-intake-workflow.md](docs/05-model-intake-workflow.md)).

### Definition & Methodology Docs

| # | Document | Purpose |
|---|----------|---------|
| 01 | [Project Charter](docs/01-project-charter.md) | Vision, audience, modality scope, non-goals, and the 5 practical dimensions. |
| 02 | [Source Landscape](docs/02-source-landscape.md) | Tiered benchmark hubs, programmatic API/CSV access, and 6-signal trust rubric. |
| 03 | [Taxonomy & Use Cases](docs/03-taxonomy-and-use-cases.md) | Capability categories, plain-English writing rules, and Use-Case Matrix. |
| 04 | [Data Schema](docs/04-data-schema.md) | Normalized YAML/JSON schemas and repository architecture. |
| 05 | [New-Model Intake Workflow](docs/05-model-intake-workflow.md) | 3-stage intake playbook (Day 0 triage → independent verification → personal blind trial) + 9-point red-flag checklist. |
| 06 | [Roadmap](docs/06-roadmap.md) | Completed Phases 0–3 execution record. |
| Ref | [Videos & Reading List](docs/references/videos-and-reading-list.md) | Curated external talks, benchmark audits, and primary papers. |

---

## Local Commands

```bash
# Set up isolated Python venv (only pyyaml + jsonschema)
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt

# Validate all YAML files against JSON Schemas + cross-file ID integrity
.venv/bin/python scripts/validate.py

# Regenerate all 6 Markdown guides in guides/
.venv/bin/python scripts/render_guides.py

# Build the zero-dependency static web explorer in dist/
.venv/bin/python scripts/build_web.py

# Sync latest Epoch AI open CC-BY model metadata into .cache/
.venv/bin/python scripts/sync/epoch_ai.py --limit 15

# Optional: sync Artificial Analysis REST API v2 (free key at artificialanalysis.ai/docs)
AA_API_KEY=your_key .venv/bin/python scripts/sync/artificial_analysis.py

# Scaffold a new schema-valid Model Intake Card when a new model launches
.venv/bin/python scripts/new_model_intake.py --id my-model --name "My Model" --provider "Lab"
```

## License

[MIT](LICENSE)
