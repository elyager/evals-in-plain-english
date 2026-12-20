# 05 — New-Model Intake Workflow

One of the primary goals of **Evals in Plain English** is answering a single recurring question whenever a new model drops:

> *"Model X just launched. Which benchmarks should I actually look at, what marketing tricks should I ignore, and which specific use cases should I consider switching it into?"*

This workflow standardizes model evaluation into a repeatable **15–30 minute process** with three clear stages: **Day 0 Triage**, **Independent Verification**, and **Personal Blind Trial**.

---

## 1. The Three-Stage Intake Process

```mermaid
flowchart LR
    A["New Model Launches"] --> B["Stage 1: Day 0 Triage<br/>(Self-Reported Snapshot)"]
    B --> C["Spot Red Flags &<br/>Check 5 Practical Dimensions"]
    C --> D["Provisional Use-Case<br/>Placement"]
    D --> E["Stage 2: Day 3–14<br/>Independent Verification"]
    E --> F["Shortlist 2–3 Finalists via<br/>Tier 1 & Tier 2 Hubs"]
    F --> G["Stage 3: Personal Blind Trial<br/>(Saved Prompts & Failure Traces)"]
    G --> H["Final Placement Card<br/>(Keep / Switch / Watch)"]
```

### Stage 1 — Day 0 Triage (Launch Day)
On launch day, only the lab's announcement blog and model card exist. Create a provisional record (`verification_status: day0_self_reported`):
1. **Extract only Tier 1/2-aligned benchmarks** from the launch table (e.g., *FrontierCode 2.0*, *SWE-bench Pro*, *Terminal-Bench*, *GPQA Diamond*, *HLE*, *ARC-AGI-2*, *TAU-bench*, *OSWorld 2.0*, *MMMU-Pro*, *MRCR v2*, *SimpleQA*). Ignore retired/saturated filler (*MMLU*, *HumanEval*, *GSM8K*, *SWE-bench Verified*).
2. **Run the Marketing Red-Flag Check** (Section 2 below) and log any caveats directly on the score entries.
3. **Fill in the 5 Practical Dimensions immediately:** pricing ($/1M in/out/cached), advertised context, open-weights license & parameter count, and early latency/reasoning-mode notes.
4. **Assign provisional placements:** Identify 2–4 candidate use cases where the model *might* beat your current default — mark it `watch_until_verified`.

### Stage 2 — Independent Verification (Days 3–14)
Wait until independent hubs run the model under standardized harnesses, then promote the card to `independently_verified`:
1. **Artificial Analysis:** Check Intelligence Index v5 pillars, **cost per task**, **time per task**, TTFT, tok/s, `AA-Omniscience` (non-hallucination), `AA-Briefcase`, `GDP.pdf`, `Terminal-Bench`, and `AA-3D`.
2. **Epoch AI Benchmarking Hub:** Check standardized runs on `FrontierMath`, `GPQA Diamond`, `ARC-AGI-2`, and software engineering tracks.
3. **Human Preference & Creative/UI Arenas:** Check `Arena.ai` (Coding, WebDev, Image-to-WebDev, Vision, Search, Creative Writing, 3D) and `DesignArena` (Web/UI, Games, 3D).
4. **Specialist Leaderboards:** Check `LiveBench` (anti-contamination sanity check), `Aider Polyglot` (code-editing friction), `EQ-Bench` (prose & emotional nuance), `TAU-bench` (`pass^k` reliability), and `OSWorld 2.0` (if computer-use capable).
5. **Shortlist & Update Placement:** Narrow each use case down to 2–3 finalists comparing capability *and* the 5 practical dimensions.

### Stage 3 — Personal Blind Trial (Real-Work "Vibe" Verification)
Public benchmarks narrow 20+ models down to a **shortlist of 2–3 finalists** — they cannot capture model *jaggedness*, communication clarity, or the exact quirks of your codebase and workflow:
1. **Maintain a personal prompt bank:** Every time a model trips up on your real work, save the prompt and context as a reusable failure trace.
2. **Test finalists blindly where possible:** Run the same saved prompts across your top 2–3 candidates (with the same harness/default settings you actually use) without staring at the model name.
3. **Give it a few real days:** Watch for drift, silent regressions, over-eager side quests, or poor clarifying questions before replacing your daily driver.

---

## 2. The Marketing Red-Flag Checklist

Before trusting any number from a launch blog post, check these nine traps:

| Red Flag | What Labs Do | What to Do Instead |
| :--- | :--- | :--- |
| **1. Effort / Compute Mismatch** | Compare their new model at `max` reasoning effort against competitors' `medium` or default effort. | Always log `effort_setting` and compare **cost per task** and **time per task** alongside accuracy. |
| **2. Custom Harness / Scaffold** | Wrap their model in a proprietary multi-retry agent scaffold while quoting a competitor's vanilla score. | Wait for identical-harness runs from Tier 1/2 hubs (Artificial Analysis, Epoch, SWE-bench, Terminal-Bench). |
| **3. `pass@k` vs. `pass@1` / `pass^k`** | Show "best of 16 attempts" (`pass@16`) or cherry-picked majority vote instead of single-shot (`pass@1`) or consistent reliability (`pass^k`). | Flag non-`pass@1` scores explicitly; for agents, look at `pass^k` (TAU-bench). |
| **4. Truncated Y-Axes & Selective Benchmarks** | Omit benchmarks where the model regressed (e.g., omit *AA-Omniscience* when hallucinations went up, or omit *DesignArena* when UI regressed). | Check our Use-Case Matrix for *missing* primary benchmarks — silence is itself a signal. |
| **5. Advertised vs. Effective Context** | Headline "1M–2M context window!" with zero multi-needle retrieval data. | Look for *MRCR v2 (8-needle)* or *AA-Briefcase* scores at high token lengths before trusting huge contexts. |
| **6. Retired Benchmark Padding** | Fill half the launch table with saturated evals (*MMLU*, *GSM8K*, *HumanEval*, *1-needle NIAH*, *SWE-bench Verified*). | Cross them off immediately using [03-taxonomy-and-use-cases.md §4](03-taxonomy-and-use-cases.md). |
| **7. Benchmark Age / Half-Life & Benchmaxxing** | Cite an unrefreshed public benchmark (>6–12 months old) or small open-weight models claiming flagship parity that collapse in real multi-step work. | Check benchmark freshness and look for perturbation/anti-benchmaxxing tests like **MaxxBench** and dynamic arenas (**Arena.ai**). |
| **8. Noise & Non-Monotonic Effort Scaling** | Trumpet a 1–2% lead on a small test set, or report scores where `medium` > `high` > `xhigh` < `max` erratically. | Treat 1–2% gaps on small suites as noise; erratic effort scaling signals a noisy benchmark rather than real capability gains. |
| **9. Funding Conflicts & Pre-Release Variants** | Highlight scores on a benchmark funded/accessed by the lab, or a private chat-tuned variant different from the shipped weights. | Verify funding disclosures (e.g., FrontierMath) and confirm the benchmarked checkpoint matches the public API/weights you actually get. |

---

## 3. Placement Tiers (How We Place a Model Per Use Case)

Rather than an arbitrary 1–10 overall score, each model gets placed per relevant use case into one of five actionable tiers:

| Tier | Plain-English Meaning |
| :--- | :--- |
| **`best_in_class`** | Top-1 or statistically tied for #1 on the primary evals for this use case, with acceptable practical tradeoffs. Strong candidate as your default choice. |
| **`top_tier`** | Within striking distance of #1; worth choosing if you prefer its ecosystem, style, reliability, or tooling integration. |
| **`strong_value`** | Slightly behind frontier quality (e.g., 5–10% lower) at a fraction of the cost, much faster latency, or runnable locally as open weights. |
| **`viable`** | Usable in a pinch (e.g., if you only want one vendor), but clearly outperformed by specialists. |
| **`weak`** | Poor fit for this use case — avoid unless forced by constraints. |

---

## 4. Model Intake Card Template (Quick Human-Readable Summary)

Every YAML file under `data/models/<YYYY-MM>/<model-id>.yaml` maps cleanly to this concise summary card:

```markdown
# Model Intake Card: <Model Name>

- **Provider:** <Provider> | **Released:** YYYY-MM-DD | **Intake Date:** YYYY-MM-DD
- **Verification Status:** `day0_self_reported` / `partially_verified` / `independently_verified`
- **Weights & Hosting:** Proprietary / Open-Weights (<License>, <Total/Active Params>, <Hardware Tier>)

## 5 Practical Dimensions Snapshot
- **Reliability & Hallucination:** <Non-hallucination score / TAU-bench pass^k / key notes>
- **Cost & Value:** $<in> / $<out> per 1M tokens (cached: $<cached>) | Cost-per-task tier: <tier>
- **Speed & Latency:** <tok/s> | TTFT: <sec> | Reasoning profile: <instant / configurable / slow>
- **Open-Weights / Local:** <Yes/No + hardware needed>
- **Effective Context:** <Advertised> advertised → <Effective recall notes from MRCR v2 / Briefcase>

## Key Verified Scores (By Category)
| Category | Benchmark | Score | Source Tier | Effort / Harness | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Coding | FrontierCode 2.0 / SWE-bench Pro | — | — | — | — |
| Terminal | Terminal-Bench 4.1 | — | — | — | — |
| Web & 3D | DesignArena / AA-3D | — | — | — | — |
| Reasoning | HLE-Diamond / ARC-AGI-2 | — | — | — | — |
| Reliability | AA-Omniscience / TAU-bench | — | — | — | — |
| Long Context | MRCR v2 (8-needle) | — | — | — | — |

## Red Flags & Caveats Noted
- <e.g., Launch chart used high reasoning effort; independent non-hallucination score still pending>

## Use-Case Placement Verdict
- **Best-in-Class / Switch Candidate For:** <list specific use cases + why>
- **Strong Value / Fast Alternative For:** <list specific use cases + why>
- **Avoid / Keep Current Default For:** <list specific use cases + why>

**Bottom Line (2 sentences):** <Plain-English takeaway on exactly where this model belongs in a builder's stack.>
```
