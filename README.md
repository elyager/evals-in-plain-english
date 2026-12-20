# Evals in Plain English

> A practical decoder ring for AI benchmarks — translating scores into plain English, mapping evals to real-world use cases, and providing a repeatable framework to evaluate and place every new AI model.

## Why This Exists

Every time a new AI model launches, announcement blogs flood the internet with bar charts: *SWE-bench Verified*, *Terminal-Bench 4.1*, *HLE-Diamond*, *TAU-bench*, *DesignArena*, *MRCR v2*, *AA-Briefcase*...

Most builders and power users don't actually care about benchmark acronyms. They want answers to two practical questions:

1. **For a specific job** (e.g., *refactoring a large repo*, *running CLI/DevOps tasks*, *building an interactive 3D Three.js scene*, *analyzing a 200-page PDF*), **which evals actually predict real-world quality — and which model should I use?**
2. **When a new model drops**, **which benchmarks matter, what caveats should I watch for, and which specific use cases does this model win or lose?**

**Evals in Plain English** bridges that gap by maintaining:
- **Evergreen structured knowledge** (YAML/JSON + readable Markdown) explaining what each major benchmark tests, how it is graded, what it means in everyday workflow terms, and where it can mislead you.
- **A use-case decision framework** linking concrete tasks to primary/secondary evals *plus* five real-world constraints: reliability/hallucination, cost per task, speed/latency, open-weights/local availability, and effective long-context accuracy.
- **A repeatable new-model intake workflow** (separate from the evergreen taxonomy) so new releases can be systematically placed without rebuilding the guide every month.

## Project Status

**Current phase:** Phase 3 Complete — All Modalities (11 LLM/Agent + 4 Generative Media & Native 3D), Dec 2026 Baseline Model Cohort, Sync Scripts & Zero-Dependency Static Web Explorer (`dist/`).

## Generated Guides & Web Explorer

Auto-generated from validated YAML in `data/`:

| Deliverable | What's Inside |
| :--- | :--- |
| [Static Web Explorer](dist/index.html) | Zero-dependency interactive explorer (`scripts/build_web.py`) with Use-Case Finder, Benchmark Decoder, Model Cohort + Pareto chart, and Don't Be Fooled checklist. |
| [Use-Case Recommendations (Dec 2026)](guides/use-case-recommendations.md) | Best-in-Class, Strong Value, and Open-Weights picks across Phase 1 use cases. |
| [Model Intake Cards (Dec 2026)](guides/model-intake-cards.md) | Structured evaluation cards for the 8-model baseline cohort (pricing, speed, context, open-weights, verified scores, and verdicts). |
| [Benchmarks Cheat Sheet](guides/benchmarks-cheat-sheet.md) | All 50 active benchmarks grouped across all 15 capability categories (11 LLM/Agent + 4 Generative Media & Native 3D). |
| [Use-Case Playbook](guides/use-case-playbook.md) | All 24 real-world builder use cases (18 LLM/Agent + 6 Generative Media & Native 3D) mapped to primary/secondary/ignore evals and the 5 practical dimensions. |
| [Retired & Saturated Evals](guides/retired-evals.md) | The 8-benchmark "Don't Be Fooled" watchlist (including `SWE-bench Verified`, `DeepSWE`, `MMLU`, `HumanEval`) and their modern replacements. |
| [Sources Directory](guides/sources-directory.md) | Tiered directory of all 25 benchmark hubs, specialist arenas, and data access endpoints. |

### Validate, Sync, Generate Guides & Build Web Explorer

```bash
.venv/bin/python scripts/validate.py
.venv/bin/python scripts/render_guides.py
.venv/bin/python scripts/build_web.py
.venv/bin/python scripts/sync/epoch_ai.py --limit 15
.venv/bin/python scripts/new_model_intake.py --id my-model --name "My Model" --provider "Lab"
```

## Definition Documents

| # | Document | Purpose |
|---|----------|---------|
| 01 | [Project Charter](docs/01-project-charter.md) | Vision, goals, non-goals, audience & tone, Phase 1 vs. Phase 2 modality scope, and the 5 practical decision dimensions. |
| 02 | [Source Landscape](docs/02-source-landscape.md) | Curated catalog of major aggregators, arenas, and independent eval suites, plus API/CSV data access and source trustworthiness criteria. |
| 03 | [Taxonomy & Use Cases](docs/03-taxonomy-and-use-cases.md) | Capability categories, plain-English writing rules, and the initial Use-Case Matrix mapping real tasks to specific benchmarks. |
| 04 | [Data Schema & Repo Architecture](docs/04-data-schema.md) | Structured YAML/JSON schemas (`benchmarks`, `categories`, `use-cases`, `sources`, `models`) designed to stay human-editable now and power a web app or CLI later. |
| 05 | [New-Model Intake Workflow](docs/05-model-intake-workflow.md) | Step-by-step process and Model Intake Card template for evaluating and placing newly released models without falling for marketing charts. |
| 06 | [Roadmap](docs/06-roadmap.md) | Phased execution plan from Phase 0 definition through Phase 1 catalog build, data sync, and Phase 2/3 expansion. |
| Ref | [Videos & Reading List](docs/references/videos-and-reading-list.md) | Curated external videos, benchmark audits, and primary research informing this project. |

## Core Design Principles

1. **Plain English first, rigor underneath.** Every benchmark entry explains *what the model actually has to do* and *what a high score feels like in daily use* — without stripping away critical caveats like contamination, harness/scaffolding differences, or saturation.
2. **Evergreen taxonomy, decoupled live scores.** What *Terminal-Bench* measures changes slowly; who sits at #1 changes every two weeks. The knowledge layer and the model-snapshot layer are strictly separated.
3. **Structured data as the source of truth.** Core definitions live in schema-validated YAML/JSON so they can generate Markdown handbooks today and power interactive web UIs, comparison filters, or agent skills tomorrow.
4. **Use cases drive benchmark selection, not the reverse.** Benchmarks earn a spot in the catalog because they illuminate a real builder workflow, not because they look impressive on a slide deck.
