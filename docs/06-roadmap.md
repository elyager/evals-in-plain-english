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

## Phase 1 — Evergreen Structured Knowledge Base (LLMs & Agents)
**Goal:** Build the core, schema-validated plain-English benchmark encyclopedia and use-case playbook.

- [ ] **JSON Schemas & Validator (`schemas/`, `scripts/validate.py`):** Enforce schema integrity and cross-file ID references (`benchmark_id`, `category_id`, `source_id`, `use_case_id`).
- [ ] **Source Registry (`data/sources/`):** Structured YAML files for ~12–15 Tier 1 & Tier 2 sources (Artificial Analysis, Epoch AI, Arena.ai, DesignArena, LiveBench, Scale SEAL, Vals AI, SWE-bench, Terminal-Bench, OSWorld, Sierra/TAU-bench, METR, ARC Prize, CAIS, EQ-Bench).
- [ ] **Category Registry (`data/categories/categories.yaml`):** All 11 Phase 1 capability categories + Phase 2 placeholders.
- [ ] **Plain-English Benchmark Catalog (`data/benchmarks/`):** ~30–35 deeply researched YAML files covering all anchor Phase 1 evals plus a `retired/` or `status: retired` set for the "Don't Be Fooled" watchlist.
- [ ] **Use-Case Playbook Data (`data/use-cases/`):** Structured YAML for all 18 Phase 1 use cases with primary/secondary/ignore evals and priorities across the 5 practical dimensions.
- [ ] **Markdown Generator (`scripts/render_guides.py`):** Auto-generate clean, always-in-sync Markdown guides in `guides/` (`benchmarks-cheat-sheet.md`, `use-case-playbook.md`, `retired-evals.md`) directly from `data/`.

---

## Phase 2 — Model Intake Baseline & Optional Data Sync
**Goal:** Put the framework to work on real current models and make updates low-effort.

- [ ] **Baseline Frontier & Open-Weight Cohort (`data/models/`):** Create verified Model Intake Cards for a core reference set of current leading models (frontier closed models + top open-weights models) so every Phase 1 use case has concrete model placements.
- [ ] **Use-Case Recommendation Matrix:** Auto-render a *"Current Best / Strong Value / Open-Weight Pick per Use Case"* table from `data/models/` + `data/use-cases/`.
- [ ] **Semi-Automated Data Sync (`scripts/sync/`):**
  - Optional **Artificial Analysis API v2** connector (syncs Intelligence Index, pricing, speed/TTFT, context).
  - Optional **Epoch AI CC-BY CSV** importer (syncs standardized FrontierMath, GPQA, ARC-AGI, SWE-bench scores).
- [ ] **Intake Helper Script / AI Skill:** Small script or prompt workflow to scaffold a new `data/models/<YYYY-MM>/<model-id>.yaml` card quickly when a new model launches.

---

## Phase 3 — Multimodal Expansion & Interactive Interface
**Goal:** Expand modalities and turn the structured dataset into an interactive experience.

- [ ] **Phase 2 Modality Expansion:** Add standalone generative media categories, benchmarks, and use cases:
  - Image Generation & Image Editing (`AA-Image`, Arena Image)
  - Video Generation & Video Editing (`AA-Video`, Arena Video)
  - Audio: STT, TTS, and Real-Time Speech-to-Speech Voice Agents
  - Native 3D Asset / Mesh / World Generation
- [ ] **Interactive Frontend / Explorer (Optional):** Lightweight static web app (e.g., Astro / Vite / Next.js) reading directly from `data/` allowing users to:
  - Click a **Use Case** → see plain-English evals + ranked models filtered by cost, speed, open-weights, or hallucination tolerance.
  - Click any **Benchmark** → read the 60-second plain-English explainer + caveats.
  - Compare 2–3 models head-to-head across specific tasks rather than a single global score.

---

## Open Questions to Revisit Before Starting Phase 1

1. **Git initialization:** Should we initialize this folder as a Git repository right away (and add `.gitignore` / clean initial commit)?
2. **Validation tooling language:** Do you prefer lightweight **Python** (`pyyaml` + `jsonschema`) or **TypeScript/Node** (`zod` / `ajv`) for `scripts/validate.py` and `scripts/render_guides.py` (especially if you might later build a TypeScript web app on top)?
3. **Custom use cases:** Are there any specific personal or work use cases missing from the 18-item matrix in [03-taxonomy-and-use-cases.md](03-taxonomy-and-use-cases.md) that you want added before we populate Phase 1?
