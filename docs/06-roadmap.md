# 06 — Project Roadmap

This roadmap breaks **Evals in Plain English** into clean, shippable phases so every milestone produces immediately usable value while building toward a richer toolset.

---

## Phase 0 — Project Definition & Architecture *(Current — Complete)*
**Goal:** Align on scope, sources, taxonomy, data schema, and model intake workflow before writing the catalog.

- [x] Project Charter & scope boundaries ([01-project-charter.md](01-project-charter.md))
- [x] Source Landscape & trustworthiness rubric ([02-source-landscape.md](02-source-landscape.md))
- [x] Capability Taxonomy & initial 18-item Use-Case Matrix ([03-taxonomy-and-use-cases.md](03-taxonomy-and-use-cases.md))
- [x] Structured YAML/JSON Data Schema & repo architecture ([04-data-schema.md](04-data-schema.md))
- [x] Repeatable New-Model Intake Workflow & card template ([05-model-intake-workflow.md](05-model-intake-workflow.md))

---

## Phase 1 — Evergreen Structured Knowledge Base (LLMs & Agents) *(Complete)*
**Goal:** Build the core, schema-validated plain-English benchmark encyclopedia and use-case playbook.

- [x] **JSON Schemas & Validator (`schemas/`, `scripts/validate.py`):** Enforce schema integrity and cross-file ID references (`benchmark_id`, `category_id`, `source_id`, `use_case_id`).
- [x] **Source Registry (`data/sources/`):** Structured YAML files for 25 Tier 1, companion, and Tier 2/3 sources (Artificial Analysis, Epoch AI, Arena.ai, Slopalytics, DesignArena, LiveBench, Scale SEAL, Vals AI, SWE-bench, DeepSWE, MaxxBench, SyntaxBench, Terminal-Bench, OSWorld, Sierra/TAU-bench, METR, ARC Prize, CAIS, EQ-Bench, etc.).
- [x] **Category Registry (`data/categories/categories.yaml`):** All 11 Phase 1 capability categories + 4 Phase 2 placeholders.
- [x] **Plain-English Benchmark Catalog (`data/benchmarks/`):** 47 deeply researched YAML files (39 active/approaching-ceiling + 8 saturated/retired watchlist).
- [x] **Use-Case Playbook Data (`data/use-cases/`):** Structured YAML for all 18 Phase 1 use cases with primary/secondary/ignore evals and priorities across the 5 practical dimensions.
- [x] **Markdown Generator (`scripts/render_guides.py`):** Auto-generates 4 always-in-sync Markdown guides in `guides/` directly from `data/`.

---

## Phase 2 — Model Intake Baseline & Optional Data Sync *(Complete)*
**Goal:** Put the framework to work on real current models and make updates low-effort.

- [x] **Baseline Frontier & Open-Weight Cohort (`data/models/2026-12/`):** Verified Model Intake Cards for 8 leading Dec 2026 models (5 proprietary + 3 open-weights: `gpt-6-3-astra`, `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `gemini-4-neon`, `kimi-k3-1-pro`, `deepseek-v4-1-flash`, `qwen3-8-27b`).
- [x] **Use-Case Recommendation Matrix (`guides/use-case-recommendations.md` & `guides/model-intake-cards.md`):** Auto-rendered *"Current Best / Strong Value / Open-Weight Pick per Use Case"* table from `data/models/` + `data/use-cases/`.
- [x] **Semi-Automated Data Sync (`scripts/sync/`):**
  - **Epoch AI CC-BY CSV** importer (`scripts/sync/epoch_ai.py`) — verified live (3,743 rows cached).
  - **Artificial Analysis API v2** connector (`scripts/sync/artificial_analysis.py`) — ready to run with `AA_API_KEY`.
- [x] **Intake Scaffolder (`scripts/new_model_intake.py`):** CLI script to scaffold a schema-valid `data/models/<YYYY-MM>/<model-id>.yaml` card in seconds whenever a new model launches.

---

## Phase 3 — Multimodal Expansion & Interactive Interface *(Complete)*
**Goal:** Expand modalities and turn the structured dataset into an interactive experience.

- [x] **Phase 2 Modality Expansion (`data/benchmarks/`, `data/use-cases/`):** Added 11 standalone generative media & native 3D benchmarks and 6 use cases covering:
  - Image Generation & Image Editing (`aa-image-t2i`, `aa-image-editing`, `arena-image-gen`)
  - Video Generation & Video Editing (`aa-video-t2v`, `aa-video-i2v`, `arena-video`)
  - Audio: STT, TTS, and Real-Time Speech-to-Speech Voice Agents (`aa-stt`, `aa-tts`, `aa-voice-agents`)
  - Native 3D Asset / Mesh & World Generation (`arena-3d-gen`, `world-models-spatial`)
- [x] **Interactive Static Web Explorer (`scripts/build_web.py` → `dist/index.html`):** Zero-dependency static site compiled directly from `data/` with live Use-Case Finder, Plain-English Benchmark Decoder, Dec 2026 Model Cohort + Terminal-Bench 4.1 Pareto chart, and Don't Be Fooled checklist, gated by `lighthouserc.json`.

---

## Open Questions to Revisit Before Starting Phase 1

1. **Git initialization:** Should we initialize this folder as a Git repository right away (and add `.gitignore` / clean initial commit)?
2. **Validation tooling language:** Do you prefer lightweight **Python** (`pyyaml` + `jsonschema`) or **TypeScript/Node** (`zod` / `ajv`) for `scripts/validate.py` and `scripts/render_guides.py` (especially if you might later build a TypeScript web app on top)?
3. **Custom use cases:** Are there any specific personal or work use cases missing from the 18-item matrix in [03-taxonomy-and-use-cases.md](03-taxonomy-and-use-cases.md) that you want added before we populate Phase 1?
