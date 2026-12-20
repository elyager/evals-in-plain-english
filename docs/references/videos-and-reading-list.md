# References — Videos & Reading List

Curated videos, papers, and articles worth keeping as evergreen references for **Evals in Plain English**.

---

## 1. *Do We Know Which Models Are Actually Good?* — Syntax (Scott Tolinski)

- **URL:** https://www.youtube.com/watch?v=tnjCqKhIvbM
- **Channel:** [Syntax](https://www.syntax.fm) (Host: Scott Tolinski; Guests: Justin Schroeder, Peter Gostev, Theo Browne; Blind Graders: Wes Bos, CJ Reynolds, Randy)
- **Published:** 2026-12-18 | **Duration:** 31:24
- **Core thesis:** Benchmarks are useful as a **rough tier filter**, not a final verdict. Every benchmark has a rapidly shrinking half-life due to Goodhart's Law, RL optimization, benchmaxxing, and the gap between crisp deterministic tests and fuzzy daily work.

### Benchmarks, Leaderboards & Sites Mentioned

| Name | URL | Category / Role in Video |
| :--- | :--- | :--- |
| **SyntaxBench** | https://bench.syntax.fm | Scott Tolinski's custom benchmark (27 real-world tasks across web design, CLI tools, CSS motion explainers, bug fixing, and DaVinci Resolve video editing; >1,000 runs combining automated checks with blind human "vibe" ratings). |
| **Artificial Analysis** | https://artificialanalysis.ai | Recommended first-stop aggregator to narrow ~20 models into tiers and see how open-weight models compare to frontier models. |
| **Arena (formerly LMArena)** | https://arena.ai | Recommended dynamic blind human-preference arena; also covers the Llama 4 pre-release controversy and updated rules. |
| **SWE-bench Verified** | https://www.swebench.com/ | Highlighted as a cautionary tale: useful for ~18 months before OpenAI dropped it (Feb 2026) due to GitHub training contamination and ~60% flawed/unclear tests in an audit of 138 o3 failures. |
| **DeepSWE** (Datacurve) | https://deepswe.datacurve.ai | 113 newly written multi-file long-horizon coding tasks (launched May 2026) that saturated/lost signal within ~2 months of going public. |
| **MaxxBench** (unLAP) | https://unlap.ai/maxxbench/research/why-maxxbench/ | Anti-benchmaxxing test that perturbs DeepSWE tasks (e.g., altering file names and small details) to expose models that memorized/overfit rather than generalized. |
| **FrontierMath** (Epoch AI) | https://epoch.ai/blog/openai-and-frontiermath | Discussed as an example of funding/disclosure caveats (OpenAI funded FrontierMath and had access to most problems/solutions under a verbal no-training agreement). |
| **Model Zen Garden** | https://modelzengarden.com | Built by guest Justin Schroeder ([Standard Agents](https://standardagents.ai)). |
| **ImageNet** *(historical)* | — | Historical baseline illustrating benchmark lifespan shrinkage: ~7 years (2010–2017) vs. ~18 months (SWE-bench Verified) vs. ~2 months (DeepSWE). |

### Papers, Blog Posts & Primary Sources Cited

- **OpenAI:** [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
- **unLAP:** [Why MaxxBench (DeepSWE benchmaxxing research)](https://unlap.ai/maxxbench/research/why-maxxbench/)
- **Paper:** [The Leaderboard Illusion (arXiv:2504.20879)](https://arxiv.org/abs/2504.20879) — Meta's 27 private Llama 4 variants tested on LMArena before launch.
- **Arena Policy:** [Arena pre-release testing policy](https://arena.ai/blog/policy/) — Rules requiring leaderboard scores to match shipped models.
- **Epoch AI:** [OpenAI and FrontierMath](https://epoch.ai/blog/openai-and-frontiermath)
- **FlowingData:** [OpenAI botches the charts in GPT-5 introduction](https://flowingdata.com/2025/08/07/openai-botches-the-charts-in-gpt-5-introduction/)
- **OpenAI:** [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- **Guest Projects:** [Standard Agents](https://standardagents.ai) | [T3 Chat](https://t3.chat)

### Key Takeaways Integrated Into This Project

1. **Benchmark half-life is shrinking fast:** ImageNet (~7 yrs) → SWE-bench Verified (~18 mos) → DeepSWE (~2 mos). Even private evals degrade over time via Goodhart's Law and RL environment similarity.
2. **Perturbation benchmarks catch benchmaxxing:** Tools like *MaxxBench* (modifying filenames/details in existing evals) expose overfitting — especially in small models claiming frontier parity that collapse 8 minutes into real work.
3. **Reasoning-effort monotonicity exposes noisy benchmarks (Theo Browne):** If a benchmark scores `medium` higher than `high`, `xhigh` lower, and `max` higher again, treat the benchmark itself as noisy.
4. **Harness & run variance still swing qualitative tasks:** In SyntaxBench's blind web design test, the exact same model (*Sonnet 5.5*) earned both **1 star** (Pi, high effort) and **5 stars** (Claude Code, medium effort), while deterministic scripts gave 15 of 22 websites 100/100 despite huge quality differences to human eyes.
5. **Model jaggedness explains why "vibes" matter:** Training on deterministic pass/fail tests creates uneven peaks — a model can nail hard coding puzzles while failing to explain root causes clearly or looping nonsensically during real user workflows.
6. **Practical 3-step selection playbook (Chapter 5):**
   - Narrow 20+ models down to 2–3 finalists using **Artificial Analysis** + **Arena.ai**.
   - Filter launch charts with **5 checks**: (1) Who ran/funded it? (2) Setup (harness, effort, retries)? (3) Benchmark age/half-life? (4) Gap size & effort-level noise? (5) Does it actually resemble *your* job?
   - **Save your own failure prompts/traces** and run finalists blindly on your real projects for a few days before switching.
