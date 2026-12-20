# 03 — Capability Taxonomy & Use-Case Matrix

This document defines how we group AI benchmarks into plain-English capability categories, the editorial rules for translating evals, and the initial **Use-Case Matrix** connecting real tasks to the exact benchmarks and practical constraints that matter.

---

## 1. Capability Categories

### Phase 1 Categories (LLMs, Multimodal Understanding & Agents)

| ID | Category Name | Plain-English Question It Answers | Anchor Benchmarks (Initial Set) |
| :--- | :--- | :--- | :--- |
| `coding` | **Software Engineering & Coding** | Can this model navigate a real codebase, fix bugs, apply clean diffs, and solve hard algorithmic problems? | FrontierCode 2.0, SWE-bench Pro, MaxxBench (anti-benchmaxxing), Aider Polyglot, LiveCodeBench, Arena Coding |
| `terminal` | **Terminal, CLI & DevOps** | Can I drop this model into a shell and trust it to configure servers, debug builds, run scripts, and fix broken environments? | Terminal-Bench (4.0/4.1), Terminal-Bench-Science, SyntaxBench (CLI) |
| `web-and-3d-code` | **Frontend Web, UI & Code-Generated 3D** | Can this model build good-looking websites, interactive UI components, single-file apps, games, and working 3D/Three.js scenes? | DesignArena (Web/UI/Games/3D), Arena WebDev, Arena Image-to-WebDev, SyntaxBench (Web/CSS), AA-3D, SpatialBench |
| `computer-use` | **Desktop GUI & Browser Agents** | Can this model look at a screen, click buttons, fill forms, and drive real desktop or web apps across multi-step workflows? | OSWorld (Verified / 2.0), WebArena, WebVoyager, METR Time-Horizon |
| `tool-use-and-reliability` | **Tool Use, Workflows & Reliability** | When wired into APIs and business rules, does it call tools accurately and succeed *consistently* across every run? | TAU-bench / tau2-bench (`pass^k`), AutomationBench-AA, Arena Agent |
| `reasoning-and-science` | **Deep Reasoning, Math & Science** | Can this model solve genuinely novel logic puzzles, PhD-level science, and research-grade math without relying on memorization? | ARC-AGI-2, HLE-Diamond, GPQA Diamond, FrontierMath, CritPt v2, LiveBench Reasoning |
| `knowledge-work` | **Knowledge Work & Document Processing** | Can this model synthesize messy multi-file projects, dense PDFs, spreadsheets, and enterprise domain workflows (finance/legal)? | AA-Briefcase v1.1, GDP.pdf, Vals AI Finance / Legal / Enterprise suites |
| `long-context` | **Long Context & Memory** | When I paste a huge codebase, book, or 50 documents, does it actually remember and cross-reference details buried in the middle? | MRCR v2 (8-needle), AA-Briefcase (multi-file recall), long-context subsets |
| `search-and-factuality` | **Web Research, Factuality & Non-Hallucination** | When it searches the web or answers factual questions, does it find accurate answers and admit when it doesn't know instead of making things up? | AA-Omniscience (accuracy + non-hallucination), BrowseComp, SimpleQA, Arena Search |
| `vision-understanding` | **Vision & Multimodal Understanding** | Can it accurately read complex charts, engineering diagrams, screenshots, and visual layouts (not just guess from text)? | MMMU-Pro, GDP.pdf (visual pages), Arena Vision, Arena Image-to-WebDev |
| `writing-and-eq` | **Writing, Editing, Instruction Following & EQ** | Does it write natural, compelling prose, follow nuanced formatting/tone constraints, and pick up on human subtext? | EQ-Bench (Creative Writing v3 & EQ), Arena Creative Writing, LiveBench IF, Scale SEAL |

### Phase 2 Categories (Planned Expansion — Standalone Generative Media)
- `media-image` — Text-to-Image & Image Editing (`AA-Image-T2I/Editing`, Arena Image)
- `media-video` — Text-to-Video, Image-to-Video & Video Editing (`AA-Video`, Arena Video)
- `media-audio-voice` — Speech-to-Text (WER), Text-to-Speech, and Real-Time Speech-to-Speech Voice Agents (`AA-STT/TTS/Voice`)
- `media-native-3d` — Native 3D Mesh / Asset & World Models (beyond code-generated Three.js)

---

## 2. Plain-English Translation Standard

Every benchmark entry in our catalog MUST follow this five-part plain-English rubric (no raw academic abstracts copied verbatim):

1. **In one sentence:** What skill does this test? *(e.g., "Tests whether an AI can sit inside a real Linux terminal and solve messy sysadmin, build, and debugging tasks until an automated check passes.")*
2. **What the model actually has to do:** Concrete description of inputs, tools allowed, and how an answer is graded (unit tests, hidden container check, human A/B vote, or LLM judge).
3. **What a high score means for your workflow:** Practical translation of how a strong model behaves in real life.
4. **Watch out for (Caveats & Blind Spots):** Explicit warnings on contamination, saturation, harness/scaffolding sensitivity, reasoning-effort inflation, or style bias.
5. **Pair it with:** Which complementary eval or practical metric you must check alongside it (e.g., pair *Arena WebDev* with *cost/speed* or *SWE-bench* so you don't pick a model that makes pretty demos but breaks production codebases).

---

## 3. Initial Use-Case Matrix (Phase 1)

This matrix maps concrete builder use cases to the benchmarks that actually predict success, the traps to ignore, and the practical dimensions (from Charter §6) that matter most.

| # | Use Case | Primary Evals (Check First) | Secondary / Sanity Check | Common Trap / Ignore | Top Practical Dimensions |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Multi-file repo coding & bug fixing (IDE / coding agent)** | SWE-bench (Verified / Pro), FrontierCode 2.0 | Aider Polyglot, Terminal-Bench | HumanEval, single-function coding puzzles | Cost per task, Effective context, Speed |
| 2 | **Interactive pair-programming & fast code edits** | Aider Polyglot, Arena Coding | LiveCodeBench | High-reasoning-only scores with 2-minute TTFT | **Speed & TTFT**, Cost, Diff accuracy |
| 3 | **Terminal, CLI, DevOps & server debugging** | Terminal-Bench 4.1 | SWE-bench Pro, METR Time-Horizon | Chat-only coding arenas without shell execution | Reliability, Speed, Cost per task |
| 4 | **Frontend web apps, landing pages & UI components** | DesignArena (Web/UI), Arena WebDev | Arena Image-to-WebDev | Pure algorithmic coding benchmarks (LiveCodeBench) | Speed, Visual polish, Cost |
| 5 | **Design mockup / screenshot to working UI code** | Arena Image-to-WebDev, MMMU-Pro | DesignArena (Web/UI) | Text-only coding benchmarks | Vision accuracy, Speed |
| 6 | **Creating interactive 3D scenes, WebGL & browser games** | **AA-3D**, **DesignArena (3D & Game Dev)** | SpatialBench, Arena 3D Generations | Standard coding or 2D image-gen benchmarks | Code execution reliability, Cost |
| 7 | **Desktop GUI & computer-use automation** | OSWorld (Verified / 2.0) | MMMU-Pro (visual grounding), METR | Text-only tool-calling benchmarks | **Reliability (`pass^k`)**, Latency per step |
| 8 | **Browser automation & web workflows** | WebArena, WebVoyager, OSWorld 2.0 | AutomationBench-AA | Static HTML Q&A tests | Reliability, Cost per trajectory |
| 9 | **Customer support / business API tool-calling agents** | **TAU-bench / tau2-bench (`pass^k`)** | AutomationBench-AA, AA-Omniscience | Single-try (`pass@1`) demos without policy rules | **Reliability & Consistency**, Latency, Cost |
| 10 | **Deep research & multi-step web search synthesis** | BrowseComp, Arena Search | AA-Omniscience (non-hallucination), GAIA (hard) | Closed-book trivia benchmarks | **Hallucination rate**, Effective context |
| 11 | **Hard math, algorithms & scientific research** | FrontierMath, HLE-Diamond, GPQA Diamond | CritPt v2, Terminal-Bench-Science, ARC-AGI-2 | GSM8K, old MATH-500 (saturated) | Reasoning time / budget, Accuracy |
| 12 | **Novel problem solving & weird edge-case logic** | ARC-AGI-2, LiveBench (Reasoning) | HLE-Diamond | Static public reasoning sets (contaminated) | Reliability, Reasoning effort cost |
| 13 | **Analyzing dense PDFs, financial reports & multi-file projects** | **AA-Briefcase v1.1**, **GDP.pdf** | Vals AI (Finance/Enterprise), MRCR v2 | Advertised context window without recall tests | **Effective context**, Non-hallucination, Cost |
| 14 | **Chatting over huge codebases or 100k–1M token docs** | **MRCR v2 (8-needle)** | AA-Briefcase, SWE-bench (large repos) | Simple 1-needle "Needle in a Haystack" (too easy) | **Effective context**, TTFT, Prompt caching cost |
| 15 | **High-stakes factual Q&A (low tolerance for making stuff up)** | **AA-Omniscience (non-hallucination)**, SimpleQA | Scale SEAL, BrowseComp (with search) | Arena Text Elo (style bias rewards confident guesses) | **Hallucination / Calibration** |
| 16 | **Reading complex charts, diagrams & technical screenshots** | **MMMU-Pro**, GDP.pdf (visual) | Arena Vision | Original MMMU (many solvable without the image) | Vision accuracy, Cost |
| 17 | **Creative writing, copywriting, nuanced tone & coaching** | **EQ-Bench (Creative Writing v3 & EQ)**, Arena Creative Writing | LiveBench (Instruction Following) | STEM/Coding indices (high STEM ≠ good prose) | Style fit, Speed, Cost |
| 18 | **Private / local / self-hosted workflows (data stays on-prem)** | Filter any use case above by **Open-Weights eligibility** | Same task-specific evals at local quantization | Cloud-only proprietary leaderboard tops | **Open-weights & hardware tier**, Speed (tok/s) |

---

## 4. Retired & Saturated Benchmark Watchlist ("Don't Be Fooled")

When a model launch blog highlights one of these legacy benchmarks, treat it as background noise and look for the modern replacement instead:

| Legacy Benchmark | Why It's Weak Signal Today | Modern Replacement(s) |
| :--- | :--- | :--- |
| **MMLU** (original) | Saturated (>88–90% across many models) and heavily contaminated in web pretraining data. | **HLE-Diamond**, **GPQA Diamond**, **LiveBench** |
| **HumanEval / MBPP** | Tiny, single-function Python puzzles memorized by most models; says almost nothing about real software engineering. | **SWE-bench Verified/Pro**, **FrontierCode 2.0**, **Aider Polyglot**, **LiveCodeBench** |
| **GSM8K / MATH-500** | Solved by even small/cheap models; no longer differentiates reasoning quality at the frontier. | **FrontierMath**, **LiveBench Math**, **CritPt v2** |
| **Basic 1-Needle NIAH** | Finding one obvious sentence pasted into a long text is trivially solved; doesn't test real long-doc synthesis. | **MRCR v2 (8-needle)**, **AA-Briefcase**, **GDP.pdf** |
| **Original MMMU** | Many questions can be guessed from text alone without actually understanding the image. | **MMMU-Pro** |
| **Baseline GAIA / Baseline OSWorld** | Frontier agents now score ~85–90%+ on baseline sets; headroom has moved to long-horizon tasks. | **OSWorld 2.0**, **BrowseComp**, **AA-Briefcase**, **METR** |
| **SWE-bench Verified** *(retiring)* | Public GitHub fixes leaked into training data, and OpenAI's Feb 2026 audit of 138 hard failures found ~60% had flawed tests or unclear specs. | **FrontierCode 2.0**, **SWE-bench Pro**, **Terminal-Bench 4.1**, **MaxxBench** |
| **Public DeepSWE** *(unperturbed)* | Public 113-task suite saw rapid saturation/benchmaxxing within ~2 months of launch. | **MaxxBench** (perturbed DeepSWE), private/held-out coding evals, personal saved prompts |
