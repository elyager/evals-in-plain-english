# 01 — Project Charter

## 1. Mission Statement

Turn the fragmented, jargon-heavy landscape of AI benchmarks into a clear, structured, plain-English decision system that helps builders and power users:
1. Understand **what major AI evals actually measure** (and where they can mislead).
2. Map real-world **AI use cases** to the exact benchmarks and practical tradeoffs that matter.
3. Rapidly **evaluate and place any newly released model** into the specific tasks where it excels or falls short.

---

## 2. The Problem We Are Solving

AI evaluation has exploded in complexity:
- **Acronym overload:** Model launch announcements cite dozens of obscure benchmark names (*AA-Briefcase*, *HLE-Diamond*, *TAU-bench*, *MRCR v2*, *CritPt*, *OSWorld 2.0*) with little explanation of what a 5-point gain means in practice.
- **Saturated & leaked tests:** Older flagship benchmarks (like standard MMLU, HumanEval, GSM8K, or baseline GAIA) are near ceiling or contaminated by training data, making high scores misleading.
- **Hidden variables:** Two labs can report different scores on the *same* benchmark depending on the agent harness/scaffolding, reasoning effort budget ("high" vs. "low"), tool access, or pass@k retries.
- **Scoreboard ≠ Model Selection:** A model that ranks #1 on an aggregate "Intelligence Index" might still be slower, 10x more expensive, more prone to hallucinating facts, weaker at frontend aesthetics, or worse at staying reliable across a 15-turn tool-use workflow than a specialized alternative.

---

## 3. Target Audience & Editorial Voice

- **Primary audience:** Technical builders, developers, product engineers, and AI power users who choose and integrate models in daily work.
- **Voice & style:**
  - **Plain English, zero academic fluff:** Explain what the model actually *does* in the test (e.g., *"gets dropped into a real Docker container with a broken server and must fix it using shell commands until an automated check passes"* instead of *"containerized CLI agentic trajectory evaluation"*).
  - **Actionable workflow translation:** Always answer *"If a model scores high here, what does that mean for my work?"*
  - **Honest caveats up front:** Explicitly call out data contamination risk, saturation status, scaffolding/harness sensitivity, judge bias, and reasoning-token cost.

---

## 4. Core Goals & Deliverables

### Architectural Approach
**Structured data + Markdown knowledge base first**, designed so that the exact same dataset can later power an interactive web app, filterable comparison dashboard, CLI, or AI-agent skill without rewriting content.

### Separation of Concerns
1. **Evergreen Layer (slow-changing):**
   - Benchmark encyclopedia (plain-English definitions, grading method, caveats, saturation status).
   - Capability categories (clean grouping of evals).
   - Use-Case Matrix (mapping concrete tasks → primary evals, secondary evals, and practical priorities).
2. **Dynamic Layer (frequently updated):**
   - Repeatable **New-Model Intake Workflow** & standardized **Model Placement Cards**.
   - Optional automated/semi-automated sync scripts later (e.g., pulling from the Artificial Analysis public REST API and Epoch AI's open CC-BY CSVs) to attach current scores, pricing, and speed without touching the evergreen guide.

---

## 5. Modality Scope (Phased)

### Phase 1 — LLMs, Multimodal Understanding & Agents (Current Focus)
Covers text-first and multimodal-input models (including reasoning models and agentic harnesses) across:
- Software engineering, debugging, multi-file refactoring, and competitive/algorithmic coding
- Terminal, CLI, DevOps, and systems administration
- Frontend web development, UI/UX design, and **code-generated 3D / WebGL / Three.js / interactive games**
- Computer use (desktop GUI & browser automation)
- Tool use, API/workflow automation, and multi-turn policy reliability
- Deep reasoning, math, and scientific/technical research
- Knowledge work, document/PDF extraction, finance/enterprise tasks
- Multimodal *understanding* (reading screenshots, charts, diagrams, messy PDFs)
- Long-context memory, retrieval, and multi-document synthesis
- Web search, factual accuracy, and hallucination resistance
- Creative writing, editing, instruction following, and tone/EQ

### Phase 2 — Standalone Generative Media & Native 3D (Planned Expansion)
Once the Phase 1 catalog, schemas, and intake workflow are proven, expand cleanly to dedicated media generators:
- Text-to-Image & Image Editing (`AA-Image`, Arena Image Gen/Edit)
- Text-to-Video, Image-to-Video & Video Editing (`AA-Video`, Arena Video)
- Speech-to-Text (STT), Text-to-Speech (TTS), and real-time Speech-to-Speech voice agents
- Native 3D asset / mesh / explorable world generation (beyond code-generated Three.js scenes)

---

## 6. The Five Practical Decision Dimensions

Raw capability benchmarks alone cannot tell you which model to pick. Every use-case profile and model placement card in this project tracks **five practical dimensions** alongside benchmark scores:

| Dimension | What It Captures | Key Metrics / Signals |
| :--- | :--- | :--- |
| **1. Reliability & Hallucination Rate** | Does the model fail gracefully, abstain when unsure, and succeed *consistently* across repeated runs rather than getting lucky once? | Hallucination/non-hallucination rates (*AA-Omniscience*, *SimpleQA*), consistency across retries (*TAU-bench pass^k*), instruction adherence. |
| **2. Cost & Value per Task** | What does it actually cost to finish the job — accounting for verbose "thinking" tokens and agent retries, not just $/1M token sticker price? | Input/output $/1M tokens, prompt caching economics, **cost per completed task** (Artificial Analysis). |
| **3. Speed & Latency** | How long do you wait before seeing output, and how long does a full task take (especially for high-reasoning models)? | Time to First Token (TTFT), throughput (tokens/sec), **wall-clock time per task** (including reasoning time). |
| **4. Open-Weights & Self-Hosting** | Can you download the weights, run it locally, fine-tune it, or host it in a private VPC for privacy/compliance? | License (Apache 2.0 / MIT / open-weights restrictive / proprietary), parameter count (total vs. active MoE), local hardware tier. |
| **5. Effective Context & Long-Doc Accuracy** | Not the *advertised* context window (e.g., 1M tokens), but how well the model actually recalls, cross-references, and reasons deep inside long inputs. | Multi-needle retrieval & coreference (*MRCR v2 8-needle*), long-doc reasoning (*GDP.pdf*, *AA-Briefcase*), context degradation cliff. |

---

## 7. Non-Goals (Guardrails for Phase 1)

To stay focused and high-signal, this project is **not**:
- **An evaluation harness runner:** We do not run benchmarks from scratch or burn compute replicating SWE-bench or Terminal-Bench runs. We synthesize and contextualize credible independent sources.
- **A comprehensive archive of dead 2022–2023 benchmarks:** Legacy or heavily saturated tests (like standard MMLU, HellaSwag, or HumanEval) are mentioned only briefly as "retired / saturated — use X instead" so readers know to ignore them on marketing slides.
- **A real-time leaderboard scraper on Day 1:** Live automation comes *after* the taxonomy, plain-English catalog, and schemas are solid.
- **A single "best model overall" ranking:** The entire thesis of this project is that *"best overall"* is a myth — *"best for this specific use case under these constraints"* is the real answer.

---

## 8. Success Criteria

We will know Phase 1 is working when:
1. A builder can look up any of the ~30–40 most cited modern LLM/agent benchmarks and understand in **under 60 seconds** what it tests, how it's scored, and what its blind spots are.
2. A builder can pick any of ~15–20 core real-world use cases and immediately see the **top 2–4 evals that matter**, what to ignore, and which practical tradeoffs dominate.
3. When a new frontier or open-weight model launches, you can complete a **Model Intake Card in ~15–30 minutes** and know clearly which use cases it disrupts and where your existing default model still wins.
