# 02 — Benchmark Source Landscape

This document catalogs the major organizations, aggregators, arenas, and specialized benchmark suites that feed **Evals in Plain English**, along with how we evaluate source trustworthiness and how data can later be synced programmatically.

---

## 1. Source Tiers

To avoid treating vendor marketing slides the same as independent evaluations, every score or reference in this project is tagged by source tier:

| Tier | Description | Role in This Project |
| :--- | :--- | :--- |
| **Tier 1: Independent Multi-Domain Hubs** | Organizations running standardized, multi-benchmark suites or massive blind preference arenas across many labs. | Primary source of cross-model comparisons, operational metrics (cost/speed), and composite indices. |
| **Tier 2: Domain-Specific Gold Standards** | Dedicated academic, nonprofit, or open-source teams maintaining deep benchmarks for one specific skill (coding, terminal, GUI, 3D, writing, reliability). | Primary source for deep use-case accuracy — especially where composite indices blur important domain differences. |
| **Tier 3: Vendor Model / System Cards** | Benchmarks published by the model creator on launch day (OpenAI, Anthropic, Google, Meta, DeepSeek, Qwen, xAI, Mistral, etc.). | Useful on **Day 0** to build a provisional intake card, always marked `self_reported` until independently reproduced by Tier 1/2. |

---

## 2. Tier 1 — Multi-Domain Aggregators & Independent Hubs

### Artificial Analysis (`artificialanalysis.ai`)
- **URL:** https://artificialanalysis.ai/ | **API Docs:** https://artificialanalysis.ai/docs
- **What they do:** Independent benchmarking of frontier and open models combining capability scores with real-world operational metrics (**cost per task**, **time per task**, tokens/sec, TTFT, context window, and API provider hosting comparisons).
- **Flagship LLM Index (Intelligence Index v5 / v5.0.2):** Weighted equally across 4 pillars (25% each), with ~60% private/held-out datasets to fight contamination:
  - *Knowledge Work (25%):* `AA-Briefcase v1.1` (multi-file long-horizon office work), `AutomationBench-AA` (SaaS workflow automation), `GDP.pdf` (dense multi-page PDF reasoning).
  - *Coding (25%):* `FrontierCode 2.0` (maintainer-grade repo tasks), `Terminal-Bench 4.0/4.1` (CLI execution).
  - *Scientific Reasoning (25%):* `Terminal-Bench-Science`, `CritPt v2 (Hard Subset)`.
  - *General Knowledge & Reasoning (25%):* `AA-Omniscience v1.1` (accuracy + **non-hallucination** tracking), `HLE-Diamond` (refined 1,000-question Humanity's Last Exam).
- **Additional arenas/tracks:** `AA-3D` (interactive 3D/Three.js generation), Coding Agents, Search APIs, plus Phase 2 media leaderboards (Image T2I/Edit, Video T2V/I2V, TTS, STT, Voice Agents).
- **Programmatic access:** Free public REST API v2 (`https://artificialanalysis.ai/api/v2/language/models`, header `x-api-key`) returning structured JSON with scores, index version, speed, and pricing. Commercial tiers available for time-series and provider-level data.
- **Key caveat:** Intelligence Index scores typically run models at their highest reasoning effort setting — always check *cost per task* and *time per task* alongside the headline score.

### Epoch AI Benchmarking Hub (`epoch.ai/benchmarks`)
- **URL:** https://epoch.ai/benchmarks
- **What they do:** Nonprofit research institute tracking frontier AI progress, compute trends, and standardized independent runs via the **Epoch Capabilities Index (ECI)**.
- **Key benchmarks tracked / run:** `FrontierMath` (Tiers 1–3, Tier 4, open research problems), `GPQA Diamond`, `ARC-AGI-1` / `ARC-AGI-2`, software engineering benchmarks (`SWE-bench Verified`, `FrontierSWE`, `MirrorCode`, `Aider Polyglot`), and agentic/automation tasks.
- **Programmatic access:** Open data under **CC-BY license** — direct CSV downloads (e.g., `https://epoch.ai/data/all_ai_models.csv` and benchmark CSVs) plus the official `epochai` Python client (`pip install epochai`). Clearly distinguishes Epoch's own *internal runs* from *external reported runs*.
- **Key caveat:** Focused heavily on frontier scientific, mathematical, and macro-capability progress rather than everyday UX, tone, or frontend aesthetics. Also watch for funding/early-access disclosures (e.g., [Epoch's OpenAI/FrontierMath disclosure](https://epoch.ai/blog/openai-and-frontiermath)).

### Arena AI / LMArena (`arena.ai`)
- **URL:** https://arena.ai/ | **Leaderboard:** https://arena.ai/leaderboard (formerly LMSYS Chatbot Arena)
- **What they do:** The largest crowdsourced, blind A/B pairwise human preference arena using Bradley-Terry / Elo ratings.
- **Phase 1 categories:** Text/Chat (overall + hard prompts + multi-turn), Coding, **WebDev Arena** (live-rendered frontend/full-stack apps), **Image-to-WebDev** (mockup screenshot → working code), Vision/Multimodal, Search, Creative Writing, Agent Arena, and **3D Generations**.
- **Phase 2 categories:** Text-to-Image, Image Editing, Text-to-Video, Image-to-Video, Video Editing.
- **Key caveat:** Crowdsourced human voters can be swayed by formatting polish, verbosity, sycophancy, and visual flair ("style bias"). Historically, labs also tested private chat-tuned variants before launch (see [*The Leaderboard Illusion*](https://arxiv.org/abs/2504.20879)); Arena updated its [pre-release policy](https://arena.ai/blog/policy/) so leaderboard scores must match shipped models, but Elo scores should still be paired with objective, execution-verified benchmarks.

### LiveBench (`livebench.ai`)
- **URL:** https://livebench.ai/
- **What they do:** Contamination-resistant benchmark suite that continuously refreshes questions from recent papers, news, competitions, and newly generated problems, graded automatically with objective ground truth (no LLM judge).
- **Categories:** Reasoning, Coding, Mathematics, Data Analysis, Language, Instruction Following.
- **Key caveat:** Great anti-contamination signal, though tasks are generally shorter and less environment-heavy than multi-file repo or full-OS agent evals.

### Scale SEAL (`labs.scale.com/leaderboard`)
- **URL:** https://labs.scale.com/leaderboard
- **What they do:** Private, held-out evaluation suites crafted and graded by vetted domain experts to prevent training-data leakage and prompt gaming.
- **Focus areas:** Frontier reasoning, coding, instruction following, multi-turn robustness, tool use, and specialized domain expertise.
- **Key caveat:** Because test sets are private, the community cannot directly inspect individual prompts — trust relies on Scale's published methodology and auditing.

### Vals AI (`vals.ai`)
- **URL:** https://www.vals.ai/
- **What they do:** Enterprise and application-focused evaluation leaderboards emphasizing production workflows rather than academic trivia.
- **Focus areas:** Software engineering (`SWE-bench` variants), Finance Agents, Legal/Compliance, Healthcare, and multi-step enterprise tool use.
- **Key caveat:** Narrower domain coverage than general hubs, but exceptionally high signal if your use case is finance, legal, or enterprise knowledge work.

### Slopalytics (`slopalytics.com`) *(Companion Analytics & Telemetry)*
- **URL:** https://slopalytics.com/
- **What they do:** Interactive analytics and Pareto-frontier visualization dashboard (by Theo / T3) layered on top of **Artificial Analysis** benchmark data alongside real-world developer usage telemetry (e.g., T3 Code and coding harnesses).
- **Focus areas:** Intelligence vs. cost-per-task and time-per-task Pareto frontiers (linear & log scales), output token distributions, coding-specific filters, and head-to-head model/harness comparisons.
- **Key caveat:** Primarily a visualization and developer-telemetry layer rather than an independent benchmark runner — use it to spot cost/speed Pareto trade-offs and real-world coding adoption, not as an independent second vote on Artificial Analysis scores.

---

## 3. Tier 2 — Domain-Specific Gold-Standard Benchmarks

| Domain | Benchmark / Platform | Official URL | What Makes It Authoritative |
| :--- | :--- | :--- | :--- |
| **Terminal & CLI** | **Terminal-Bench** (Stanford & Laude Institute / Harbor) | https://www.tbench.ai/ | Containerized shell environments graded by hidden system-state tests; exposes tool-call and debugging failures. Includes *Terminal-Bench-Science*. |
| **Software Engineering** | **SWE-bench** (Pro / Multilingual; *Verified* retiring) | https://www.swebench.com/ | Real GitHub issues in real repositories graded by unit test suites. **Caveat:** OpenAI [stopped evaluating SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) in Feb 2026 citing public GitHub contamination and ~60% flawed/unclear tests in an audit of hard failures — prefer newer/private variants (`FrontierCode 2.0`, `SWE-bench Pro`). |
| **Long-Horizon SWE & Anti-Benchmaxxing** | **DeepSWE** (Datacurve) & **MaxxBench** (unLAP) | https://deepswe.datacurve.ai \| https://unlap.ai/maxxbench/research/why-maxxbench/ | DeepSWE introduced 113 fresh multi-file tasks (May 2026) but rapidly saturated after going public; **MaxxBench** perturbs DeepSWE tasks (changing filenames/details) specifically to expose **benchmaxxing** and overfitting. |
| **Blind Web / CLI / Creative Dev** | **SyntaxBench** (Syntax) | https://bench.syntax.fm | 27 real-world developer & media tasks (web design, CLI tools, CSS motion explainers, bug fixes, DaVinci Resolve video editing) combining deterministic checks with blind human "vibe" grading across multiple harnesses (Claude Code, Codex, Pi). |
| **Code Editing** | **Aider Polyglot** | https://aider.chat/docs/leaderboards/ | Tests multi-language code editing and diff application reliability across 6 languages — directly reflects IDE/CLI pair-programming friction. |
| **Algorithmic Coding** | **LiveCodeBench** | https://livecodebench.github.io/ | Continuously updated competitive programming tasks stamped by release date to eliminate training-data contamination. |
| **Web Dev, UI & 3D Code** | **DesignArena** (Intelligence) | https://www.designarena.ai/ | Blind human-preference Elo arena specifically for websites, UI components, single-file HTML apps, data viz, interactive games, and **Three.js / WebGL 3D**. |
| **Desktop GUI Agents** | **OSWorld** (Verified / OSWorld 2.0) | https://osworld.xlang.ai/ | Agents control a full desktop OS via screenshots, clicks, and keystrokes. OSWorld 2.0 pushes into long-horizon (>1 hour human time) workflows. |
| **Tool-Use Reliability** | **TAU-bench / tau2-bench** (Sierra) | https://taubench.com/ | Tests multi-turn business tool use + strict policy compliance, measuring **pass^k consistency** (succeeding every time, not just once). |
| **Long-Horizon Autonomy** | **METR Time-Horizon Evals** | https://metr.org/ | Measures the maximum task length (in human-equivalent hours) an autonomous agent can reliably complete end-to-end. |
| **Abstract Reasoning** | **ARC-AGI** (ARC-AGI-1 & ARC-AGI-2) | https://arcprize.org/ | Visual grid puzzles testing novel pattern induction and fluid reasoning where memorization fails. |
| **Frontier Hard Q&A** | **Humanity's Last Exam (HLE)** (CAIS / Scale) | https://agi.safe.ai/ | Crowd-sourced PhD- and research-frontier questions across disciplines; *HLE-Diamond* refines it into a cleaner 1,000-question core. |
| **Creative Writing & EQ** | **EQ-Bench** (Creative Writing v3 & EQ) | https://eqbench.com/ | Evaluates prose quality, narrative structure, emotional intelligence, and social nuance with bias-adjusted judging. |
| **Long Context** | **MRCR v2 (8-needle)** | Open / published in DeepMind & OpenAI evaluations | Forces models to recall and disambiguate multiple similar "needles" across massive context windows (up to 1M+ tokens). |
| **Multimodal Vision** | **MMMU-Pro** | https://mmmu-benchmark.github.io/ | Vision-required college-level diagrams, charts, and screenshots with 10 choices; strips out questions answerable from text alone. |
| **Web Research / Search** | **BrowseComp** / **WebArena** / **GAIA** | Various academic/lab releases | Tests multi-step web browsing, retrieval synthesis, and real browser interaction (note: baseline GAIA/WebArena are near saturation; prioritize BrowseComp and hard subsets). |
| **Spatial Reasoning** | **SpatialBench** & **AA-3D** | https://artificialanalysis.ai/ (AA-3D) | Separates pure 2D/3D geometric reasoning (SpatialBench) from interactive 3D scene coding (AA-3D / DesignArena 3D). |

---

## 4. Programmatic Data Access Strategy (For Future Sync)

We intentionally keep the **evergreen taxonomy** manual and curated, while designing the schema so **live model snapshots** can later ingest open/API sources:

1. **Artificial Analysis API v2** — Best single programmatic feed for LLM capability indices, pricing ($/1M tokens), output speed (tok/s), TTFT, and context windows. Requires a free API key (`x-api-key`).
2. **Epoch AI Open CSVs / `epochai` Client** — Best CC-BY open dataset for historical frontier benchmarks (`FrontierMath`, `GPQA`, `ARC-AGI`, `SWE-bench`) and model release metadata.
3. **Open GitHub Leaderboards** — Several Tier 2 benchmarks publish structured JSON/YAML/CSV score tables directly in public GitHub repos (e.g., `aider`, `Terminal-Bench`, `LiveBench`, `SWE-bench`, `EQ-Bench`).
4. **Manual-only sources** — Arenas or private leaderboards without clean public APIs (e.g., specific Arena.ai sub-leaderboards, Scale SEAL, DesignArena) can be captured via periodic manual snapshots during model intake.

---

## 5. Source Trustworthiness & Benchmark Quality Rubric

Every benchmark cataloged in Phase 1 gets rated against five quality signals so builders know *how much weight* to give a score:

1. **Contamination Resistance (`high` / `medium` / `low`):** Is the test set private/held-out, dynamically refreshed with timestamps, or static and widely scraped on the public web?
2. **Grading Objectivity (`execution` / `exact_match` / `human_elo` / `llm_judge`):** Does code have to pass real unit tests/container checks, or does an LLM judge / human voter grade subjective quality?
3. **Harness & Scaffolding Sensitivity (`high` / `medium` / `low`):** How much of the score comes from the underlying model vs. the agent scaffold, retry loop, or prompt engineering around it?
4. **Saturation Status (`active` / `approaching_ceiling` / `saturated` / `retired`):** Is there still meaningful headroom separating frontier models, or are top models bunched above 90%?
5. **Real-World Predictive Power (`high` / `medium` / `low`):** How closely do the benchmark tasks mirror what builders actually ship in production?
6. **Half-Life & Freshness:** Public benchmarks degrade far faster than they used to (ImageNet lasted ~7 years; SWE-bench Verified ~18 months; DeepSWE ~2 months). Always note publish/last-refresh date and whether perturbation checks (like *MaxxBench*) detect overfitting.
