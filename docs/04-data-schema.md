# 04 — Data Schema & Repository Architecture

Because this project starts as a **structured data + Markdown knowledge base** designed to later power an interactive web app, filterable table, CLI, or AI-agent skill, the data model is designed from Day 1 to be:
- **Human-readable & Git-friendly** (YAML files with clear field names and clean diffs).
- **Schema-validated** (JSON Schema files in `schemas/` so CI or local scripts catch broken links, missing fields, or invalid enum values).
- **Normalized & relational** (benchmarks, categories, sources, use cases, and model snapshots reference each other by stable `id` slugs).
- **Decoupled** (evergreen eval definitions never break when live model snapshots change).

---

## 1. Planned Repository Layout

```text
evals-in-plain-english/
├── README.md
├── docs/                          # Project definition, methodology, governance (Phase 0)
│   ├── 01-project-charter.md
│   ├── 02-source-landscape.md
│   ├── 03-taxonomy-and-use-cases.md
│   ├── 04-data-schema.md
│   ├── 05-model-intake-workflow.md
│   └── 06-roadmap.md
├── schemas/                       # JSON Schema definitions for automated validation (Phase 1)
│   ├── source.schema.json
│   ├── category.schema.json
│   ├── benchmark.schema.json
│   ├── use-case.schema.json
│   └── model-snapshot.schema.json
├── data/                          # Single source of truth (structured YAML)
│   ├── sources/                   # One YAML per source org/hub (artificial-analysis.yaml, epoch-ai.yaml...)
│   ├── categories/                # categories.yaml (Phase 1 & Phase 2 taxonomy)
│   ├── benchmarks/                # One YAML per benchmark (terminal-bench.yaml, swe-bench-verified.yaml...)
│   ├── use-cases/                 # One YAML per concrete use case (creating-3d-scenes.yaml, terminal-ops.yaml...)
│   └── models/                    # Decoupled live/point-in-time model intake cards (YYYY-MM/<model-id>.yaml)
├── guides/                        # Generated or curated readable Markdown handbooks (for GitHub reading)
│   ├── benchmarks-cheat-sheet.md
│   ├── use-case-playbook.md
│   └── retired-evals.md
└── scripts/                       # Lightweight validation, Markdown generator & future API/CSV sync (Phase 1–2)
    ├── validate.py                # Validates all YAML against schemas/ and checks cross-file ID references
    ├── render_guides.py           # Generates Markdown tables & cheat sheets from data/
    └── sync/                      # Optional future connectors (artificial_analysis.py, epoch_ai.py)
```

---

## 2. Core Entity Schemas

### 2.1 `Source` (`data/sources/<id>.yaml`)
Represents a benchmark publisher, aggregator, or leaderboard hub.

```yaml
id: artificial-analysis
name: Artificial Analysis
url: https://artificialanalysis.ai/
tier: tier_1_hub              # tier_1_hub | tier_2_specialist | tier_3_vendor
modalities:
  - llm
  - agents
  - image
  - video
  - audio
  - 3d
data_access:
  type: public_api            # public_api | open_csv | github_json | manual_only
  endpoint: https://artificialanalysis.ai/api/v2/language/models
  license: proprietary_api    # cc_by | mit | apache_2 | proprietary_api | website_only
  notes: Free API key via Insights Platform; commercial tier for time-series.
strengths:
  - Pairs capability scores with real cost-per-task and time-per-task metrics.
  - ~60% private/held-out tests in Intelligence Index v5.
caveats:
  - Headline scores typically run at maximum reasoning effort.
```

---

### 2.2 `Category` (`data/categories/categories.yaml`)
Groups benchmarks into plain-English capability areas.

```yaml
id: web-and-3d-code
name: Frontend Web, UI & Code-Generated 3D
phase: 1                      # 1 (LLMs & Agents) | 2 (Generative Media & Native 3D)
plain_english_question: >-
  Can this model build good-looking websites, interactive UI components,
  browser games, and working 3D/Three.js scenes?
description: >-
  Evaluates visual aesthetics, spatial/geometry code generation, layout fidelity,
  and functional interactive web output.
```

---

### 2.3 `Benchmark` (`data/benchmarks/<id>.yaml`)
The heart of the evergreen knowledge base.

```yaml
id: terminal-bench
name: Terminal-Bench
aliases:
  - tbench
  - Terminal-Bench 4.1
current_version: "4.1"
phase: 1
category_ids:
  - terminal
  - coding
source_id: terminal-bench-org
tracked_by_hubs:
  - artificial-analysis
official_url: https://www.tbench.ai/
repo_url: https://github.com/harbor-framework/terminal-bench

plain_english:
  one_liner: >-
    Tests whether an AI agent can operate a real Linux command line to debug
    systems, compile code, and fix broken environments end-to-end.
  how_it_works: >-
    The model is dropped into an isolated Docker container with a shell and a
    real technical goal (e.g., fix a failing build, configure a service, parse
    messy data). It runs commands iteratively, and a hidden test script checks
    whether the final system state actually works.
  high_score_means: >-
    Strong autonomous CLI/DevOps reliability — the model handles multi-step
    debugging, reads error logs instead of panicking, and uses shell tools cleanly.
  does_not_measure: >-
    UI/visual design taste, creative writing, or long-term architecture decisions
    across massive human teams.

quality_signals:
  status: active                      # active | approaching_ceiling | saturated | retired
  grading_method: execution           # execution | exact_match | human_elo | llm_judge | hybrid
  contamination_risk: low             # low | medium | high
  scaffolding_sensitivity: high       # low | medium | high
  real_world_signal: high             # high | medium | low
  score_unit: percent_pass            # percent_pass | elo | index_points | hours | error_rate
  higher_is_better: true

caveats:
  - Scores depend heavily on the agent harness (retry loops, shell timeout limits,
    and tool formatting). Always compare models tested on the same harness.
  - High-reasoning modes can score higher while taking much longer and burning
    significantly more tokens per task.

pair_with:
  - swe-bench-verified
  - tau-bench
replaces_legacy: []
last_reviewed: "2026-12-10"
```

---

### 2.4 `UseCase` (`data/use-cases/<id>.yaml`)
Maps a real-world job to the evals and practical constraints that determine the best model.

```yaml
id: creating-interactive-3d-scenes
name: Creating Interactive 3D Scenes & WebGL Games
phase: 1
category_ids:
  - web-and-3d-code
user_intent_examples:
  - Build a Three.js interactive product viewer
  - Generate a playable 3D browser mini-game in HTML/JS
  - Write procedural 3D geometry or shader demos

benchmarks:
  primary:
    - benchmark_id: aa-3d
      why: Directly grades interactive 3D Three.js scene generation via blind pairwise comparison.
    - benchmark_id: designarena-3d-gamedev
      why: Tests visual quality, playability, and 3D spatial code in rendered browser outputs.
  secondary:
    - benchmark_id: spatial-bench
      why: Checks raw 3D coordinate/rotation reasoning when complex geometry breaks.
    - benchmark_id: arena-webdev
      why: Good sanity check for overall HTML/JS/CSS stability and UI polish.
  ignore:
    - benchmark_id: livecodebench
      why: Competitive algorithms don't predict 3D visual taste or Three.js API fluency.

practical_priorities:
  # Priority levels: critical | high | medium | low
  reliability_and_hallucination: high   # Hallucinated Three.js APIs cause blank canvases
  cost_per_task: medium
  speed_and_latency: medium
  open_weights_availability: low        # Override to critical if local/private required
  effective_context: low

selection_rules_plain_english:
  - Pick models near the top of AA-3D and DesignArena 3D rather than generic Coding leaderboards.
  - Check whether the model actually renders clean geometry on the first shot without hallucinating deprecated Three.js imports.
  - If iterating interactively, favor faster models for layout tweaks and heavier reasoning models for complex physics/shaders.
```

---

### 2.5 `ModelIntakeSnapshot` (`data/models/<YYYY-MM>/<model-id>.yaml`)
Decoupled, time-stamped evaluation record created whenever a new model launches or gets re-benchmarked.

```yaml
id: example-model-v1
display_name: Example Model v1
provider: Example Labs
release_date: "2026-12-01"
intake_date: "2026-12-10"
verification_status: partially_verified   # day0_self_reported | partially_verified | independently_verified

practical_profile:
  open_weights:
    available: false
    license: proprietary                  # apache_2 | mit | open_weights_custom | proprietary
    params_total_b: null
    params_active_b: null
    local_hardware_tier: cloud_only       # laptop_16gb | workstation_64gb | single_gpu_24gb | multi_gpu | cloud_only
  cost:
    input_per_1m_usd: 3.00
    output_per_1m_usd: 15.00
    cached_input_per_1m_usd: 0.30
    cost_per_task_tier: medium            # ultra_low | low | medium | high | premium
  speed:
    tokens_per_sec: 85
    ttft_seconds: 0.9
    reasoning_wait_profile: configurable  # instant | fast | configurable | slow_deep
  effective_context:
    advertised_tokens: 200000
    reliable_recall_tier: high            # high | medium | low | unknown
    notes: Holds strong recall up to 128k on MRCR v2; degrades past 160k.
  reliability_and_hallucination:
    hallucination_tier: low               # very_low | low | medium | high | unknown
    consistency_notes: Strong pass^k on TAU-bench; rarely invents file paths.

scores:
  - benchmark_id: swe-bench-verified
    value: 74.2
    unit: percent_pass
    source_tier: tier_1_hub               # tier_1_hub | tier_2_specialist | tier_3_vendor
    source_id: epoch-ai
    effort_setting: high
    harness: mini-swe-agent
    recorded_at: "2026-12-08"
    notes: Independently reproduced by Epoch AI.

use_case_placement:
  excels_at:
    - use_case_id: multi-file-repo-coding
      tier: top_tier                      # best_in_class | top_tier | strong_value | viable | weak
      rationale: Top-3 SWE-bench and Terminal-Bench at half the cost of flagship competitors.
  weak_or_avoid_for:
    - use_case_id: creative-writing-and-eq
      rationale: Prose reads overly structured and robotic compared to EQ-Bench leaders.
  summary_verdict: >-
    Strong default daily driver for coding agents and CLI work; pair with a
    cheaper fast model for inline edits and a dedicated prose model for long-form writing.
```

---

## 3. Why This Schema Scales Cleanly

- **Zero lock-in:** Today it's plain YAML + generated Markdown readable right on GitHub or in any editor.
- **App-ready:** Dropping a static site (Next.js / Astro / Vite) or CLI on top of `data/` requires zero data migration — every benchmark, use case, practical constraint, and model score is already typed and cross-linked.
- **Honest provenance:** Every individual score records `source_tier`, `effort_setting`, `harness`, and `recorded_at`, making it impossible to accidentally mix a vendor's cherry-picked "high effort + 16 retries" number with an independent single-pass score.
