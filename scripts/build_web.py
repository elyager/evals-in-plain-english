#!/usr/bin/env python3
"""Build a zero-dependency, Lighthouse-100 static web explorer in dist/ directly from data/."""

from __future__ import annotations

import json
import math
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DIST_DIR = ROOT / "dist"


def load_dir(path: Path, recursive: bool = False) -> list[dict]:
    if not path.exists():
        return []
    paths = sorted(path.rglob("*.yaml") if recursive else path.glob("*.yaml"))
    return [yaml.safe_load(p.read_text(encoding="utf-8")) for p in paths]


def build_pareto_svg(models: list[dict]) -> str:
    tb_points = []
    for m in models:
        for sc in m.get("scores", []):
            if sc["benchmark_id"] == "terminal-bench":
                c = m["practical_profile"]["cost"]
                blended = (3 * c["input_per_1m_usd"] + c["output_per_1m_usd"]) / 4.0
                tb_points.append({"name": m["display_name"], "score": sc["value"], "blended": blended})

    w, h = 680, 250
    ml, mr, mt, mb = 56, 32, 22, 42
    pw, ph = w - ml - mr, h - mt - mb
    xmin, xmax = math.log10(2.5), math.log10(22.0)
    ymin, ymax = 62.0, 70.0

    def sx(v: float) -> float:
        return ml + (math.log10(v) - xmin) / (xmax - xmin) * pw

    def sy(v: float) -> float:
        return mt + (ymax - v) / (ymax - ymin) * ph

    parts = []
    for yt in (62, 64, 66, 68, 70):
        yy = sy(yt)
        parts.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{w - mr}" y2="{yy:.1f}" stroke="#273142" stroke-dasharray="2,3"/>')
        parts.append(f'<text x="{ml - 8}" y="{yy + 4:.1f}" text-anchor="end" fill="#a8b3c7" font-size="11" font-family="ui-monospace,monospace">{yt}%</text>')
    for xt in (3, 4, 6, 8, 12, 16, 20):
        xx = sx(xt)
        parts.append(f'<line x1="{xx:.1f}" y1="{mt}" x2="{xx:.1f}" y2="{h - mb}" stroke="#273142" stroke-dasharray="2,3"/>')
        parts.append(f'<text x="{xx:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#a8b3c7" font-size="11" font-family="ui-monospace,monospace">${xt}</text>')
    parts.append(f'<text x="{ml + pw / 2:.1f}" y="{h - 6}" text-anchor="middle" fill="#a8b3c7" font-size="11">Blended API Cost ($/1M tokens, 3:1 in:out — log scale)</text>')

    tb_sorted = sorted(tb_points, key=lambda d: d["blended"])
    frontier = []
    best_y = -1.0
    for pt in tb_sorted:
        if pt["score"] > best_y:
            frontier.append(pt)
            best_y = pt["score"]

    if len(frontier) >= 2:
        pts_str = " ".join(f"{sx(p['blended']):.1f},{sy(p['score']):.1f}" for p in frontier)
        parts.append(f'<polyline points="{pts_str}" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5,4"/>')

    offsets = {
        "Claude Sonnet 5.5": (0, 20, "middle"),
        "Gemini 4 Neon": (8, 18, "start"),
        "Claude Opus 5.5": (-10, -10, "end"),
        "Claude Fable 5.2": (-10, 15, "end"),
        "GPT-6.3 Astra": (-10, -10, "end"),
    }
    for pt in tb_points:
        cx, cy = sx(pt["blended"]), sy(pt["score"])
        col = "#34d399" if pt in frontier else "#60a5fa"
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{col}" stroke="#111827" stroke-width="2"/>')
        dx, dy, anch = offsets.get(pt["name"], (8, -8, "start"))
        parts.append(f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" text-anchor="{anch}" fill="#f1f5f9" font-size="11.5" font-weight="600">{pt["name"]} ({pt["score"]}%)</text>')

    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="width:100%;height:auto;display:block" role="img" aria-label="Terminal-Bench 4.1 Pareto Frontier chart">{"".join(parts)}</svg>'


def main() -> int:
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    sources = load_dir(DATA_DIR / "sources")
    benchmarks = load_dir(DATA_DIR / "benchmarks")
    use_cases = load_dir(DATA_DIR / "use-cases")
    models = load_dir(DATA_DIR / "models", recursive=True)
    categories = yaml.safe_load((DATA_DIR / "categories" / "categories.yaml").read_text(encoding="utf-8"))["categories"]

    payload = {
        "sources": {s["id"]: s for s in sources},
        "categories": categories,
        "benchmarks": benchmarks,
        "useCases": sorted(use_cases, key=lambda u: (u["phase"], u["name"])),
        "models": sorted(
            models,
            key=lambda m: (
                m["practical_profile"]["open_weights"]["available"],
                -(m["practical_profile"]["cost"]["output_per_1m_usd"] or 0),
            ),
        ),
        "redFlags": [
            ("Effort / Compute Mismatch", "Comparing max reasoning effort against competitors' default effort. Always check cost per task and time per task."),
            ("Custom Harness / Scaffold", "Wrapping a model in a proprietary retry scaffold while quoting a competitor's vanilla run. Wait for Tier 1/2 identical-harness runs."),
            ("pass@k vs. pass@1 / pass^k", "Showing best-of-16 attempts instead of single-shot or repeated consistency (TAU-bench pass^k)."),
            ("Selective Benchmark Omission", "Omitting benchmarks where the model regressed (e.g., AA-Omniscience or DesignArena). Silence is a signal."),
            ("Advertised vs. Effective Context", "Claiming 1M–2M context without MRCR v2 (8-needle) multi-needle recall curves."),
            ("Retired Benchmark Padding", "Filling launch tables with MMLU, GSM8K, HumanEval, 1-needle NIAH, or retiring SWE-bench Verified."),
            ("Benchmark Half-Life & Benchmaxxing", "Citing unrefreshed public benchmarks (>6–12 months old) or small models claiming flagship parity that fail MaxxBench perturbations."),
            ("Noise & Non-Monotonic Effort", "Trumpeting 1–2% gaps on small suites or erratic medium > high > xhigh < max scaling."),
            ("Funding & Pre-Release Variants", "Undisclosed benchmark funding/access or private chat-tuned variants different from shipped weights."),
        ],
    }

    active_count = sum(1 for b in benchmarks if b["quality_signals"]["status"] in ("active", "approaching_ceiling"))
    retired_count = len(benchmarks) - active_count
    pareto_svg = build_pareto_svg(models)
    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    (DIST_DIR / "data.json").write_text(data_json, encoding="utf-8")

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Evals in Plain English — AI Benchmark Decoder &amp; Use-Case Playbook</title>
  <meta name="description" content="Plain-English decoder for {len(benchmarks)} AI benchmarks across {len(categories)} categories, {len(use_cases)} real-world use cases, and {len(models)} Dec 2026 model placements.">
  <link rel="canonical" href="https://elyager.com/evals/">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%230f172a'/><text x='16' y='22' text-anchor='middle' font-size='18' font-family='sans-serif' fill='%2334d399'>E</text></svg>">
  <style>
    :root {{
      --bg: #0b1120;
      --surface: #111827;
      --surface-2: #1e293b;
      --border: #273142;
      --text: #f1f5f9;
      --muted: #a8b3c7;
      --accent: #38bdf8;
      --accent-bg: #0c2a3e;
      --green: #34d399;
      --green-bg: #0a2e23;
      --amber: #fbbf24;
      --amber-bg: #332409;
      --red: #f87171;
      --red-bg: #3b1318;
      --radius: 10px;
    }}
    * {{ box-sizing: border-box; }}
    html {{ background: var(--bg); color: var(--text); font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; line-height: 1.5; }}
    body {{ margin: 0; min-height: 100vh; }}
    a {{ color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }}
    a:hover {{ color: #7dd3fc; }}
    .container {{ max-width: 1120px; margin: 0 auto; padding: 0 20px; }}
    header {{ border-bottom: 1px solid var(--border); padding: 28px 0 20px; background: var(--surface); }}
    h1 {{ margin: 0 0 8px; font-size: clamp(1.6rem, 3vw, 2.2rem); letter-spacing: -0.02em; }}
    .lead {{ margin: 0 0 18px; color: var(--muted); max-width: 72ch; font-size: 0.98rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-top: 14px; }}
    .kpi {{ background: var(--bg); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 14px; }}
    .kpi-v {{ font-size: 1.35rem; font-weight: 700; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }}
    .kpi-l {{ font-size: 0.78rem; color: var(--muted); }}
    nav {{ background: var(--bg); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 10; }}
    .tabs {{ display: flex; flex-wrap: wrap; gap: 6px; padding: 12px 0; }}
    .tab-btn {{
      background: var(--surface); color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 8px 14px; font-size: 0.9rem; font-weight: 600; cursor: pointer;
    }}
    .tab-btn[aria-selected="true"] {{ background: var(--accent-bg); border-color: var(--accent); color: #e0f2fe; }}
    .tab-btn:focus-visible, input:focus-visible, select:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
    main {{ padding: 24px 0 48px; }}
    .panel {{ display: none; }}
    .panel.active {{ display: block; }}
    .controls {{ display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 18px; align-items: end; }}
    .field {{ display: flex; flex-direction: column; gap: 4px; min-width: 170px; flex: 1; }}
    .field label {{ font-size: 0.78rem; font-weight: 600; color: var(--muted); }}
    input, select {{
      background: var(--surface); color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 8px 10px; font-size: 0.9rem;
    }}
    .grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
    .card {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 16px; display: flex; flex-direction: column; gap: 10px; }}
    .card h2, .card h3 {{ margin: 0; font-size: 1.05rem; }}
    .meta {{ display: flex; flex-wrap: wrap; gap: 6px; font-size: 0.75rem; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-weight: 600; border: 1px solid var(--border); background: var(--surface-2); color: var(--text); }}
    .b-green {{ background: var(--green-bg); border-color: var(--green); color: #a7f3d0; }}
    .b-amber {{ background: var(--amber-bg); border-color: var(--amber); color: #fde68a; }}
    .b-red {{ background: var(--red-bg); border-color: var(--red); color: #fecaca; }}
    .b-accent {{ background: var(--accent-bg); border-color: var(--accent); color: #bae6fd; }}
    .muted {{ color: var(--muted); font-size: 0.88rem; margin: 0; }}
    .sec-lbl {{ font-size: 0.74rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin: 4px 0 2px; }}
    ul.compact {{ margin: 0; padding-left: 18px; font-size: 0.86rem; color: var(--text); }}
    ul.compact li {{ margin-bottom: 4px; }}
    .dim-row {{ display: flex; flex-wrap: wrap; gap: 6px; font-size: 0.75rem; }}
    .table-wrap {{ overflow-x: auto; background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); margin-bottom: 18px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.86rem; }}
    th, td {{ padding: 10px 12px; border-bottom: 1px solid var(--border); text-align: left; }}
    th {{ color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.03em; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.83rem; }}
    .chart-box {{ background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 16px; margin-bottom: 18px; }}
    footer {{ border-top: 1px solid var(--border); padding: 20px 0 32px; color: var(--muted); font-size: 0.84rem; }}
    .count-note {{ font-size: 0.84rem; color: var(--muted); margin: 0 0 12px; }}
    @media (max-width: 768px) {{
      .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .grid {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="container">
      <h1>Evals in Plain English</h1>
      <p class="lead">A practical decoder ring for AI benchmarks — translating acronyms into everyday workflow terms, mapping real builder use cases to the evals that actually matter, and separating signal from marketing charts.</p>
      <div class="kpis">
        <div class="kpi"><div class="kpi-v">{len(categories)}</div><div class="kpi-l">Capability Categories (11 LLM + 4 Media)</div></div>
        <div class="kpi"><div class="kpi-v">{active_count} <span style="font-size:0.85rem;color:var(--muted)">+{retired_count} retired</span></div><div class="kpi-l">Plain-English Benchmarks</div></div>
        <div class="kpi"><div class="kpi-v">{len(use_cases)}</div><div class="kpi-l">Builder Use Cases</div></div>
        <div class="kpi"><div class="kpi-v">{len(models)}</div><div class="kpi-l">Dec 2026 Baseline Models</div></div>
      </div>
    </div>
  </header>

  <nav aria-label="Primary sections">
    <div class="container">
      <div class="tabs" role="tablist">
        <button type="button" class="tab-btn" role="tab" id="tab-uc" aria-selected="true" aria-controls="panel-uc" data-tab="uc">Use-Case Finder ({len(use_cases)})</button>
        <button type="button" class="tab-btn" role="tab" id="tab-bm" aria-selected="false" aria-controls="panel-bm" data-tab="bm">Benchmark Decoder ({len(benchmarks)})</button>
        <button type="button" class="tab-btn" role="tab" id="tab-md" aria-selected="false" aria-controls="panel-md" data-tab="md">Dec 2026 Model Cohort ({len(models)})</button>
        <button type="button" class="tab-btn" role="tab" id="tab-rf" aria-selected="false" aria-controls="panel-rf" data-tab="rf">Don&apos;t Be Fooled ({retired_count})</button>
      </div>
    </div>
  </nav>

  <main class="container">
    <section id="panel-uc" class="panel active" role="tabpanel" aria-labelledby="tab-uc">
      <div class="controls">
        <div class="field">
          <label for="uc-search">Search use cases</label>
          <input id="uc-search" type="search" placeholder="e.g. 3D, terminal, PDF, voice, local…">
        </div>
        <div class="field">
          <label for="uc-phase">Modality Track</label>
          <select id="uc-phase">
            <option value="all">All Tracks (24)</option>
            <option value="1">LLMs &amp; Agents (18)</option>
            <option value="2">Generative Media &amp; Native 3D (6)</option>
          </select>
        </div>
        <div class="field">
          <label for="uc-dim">Critical Constraint Filter</label>
          <select id="uc-dim">
            <option value="all">Any Priority</option>
            <option value="reliability_and_hallucination">Reliability / Hallucination Critical</option>
            <option value="cost_per_task">Cost per Task Critical</option>
            <option value="speed_and_latency">Speed / Latency Critical</option>
            <option value="effective_context">Effective Context Critical</option>
            <option value="open_weights_availability">Open-Weights / Local Critical</option>
          </select>
        </div>
      </div>
      <p id="uc-count" class="count-note"></p>
      <div id="uc-grid" class="grid"></div>
    </section>

    <section id="panel-bm" class="panel" role="tabpanel" aria-labelledby="tab-bm">
      <div class="controls">
        <div class="field">
          <label for="bm-search">Search benchmarks</label>
          <input id="bm-search" type="search" placeholder="e.g. Terminal-Bench, MaxxBench, 3D, MRCR…">
        </div>
        <div class="field">
          <label for="bm-cat">Category</label>
          <select id="bm-cat"><option value="all">All Categories</option></select>
        </div>
        <div class="field">
          <label for="bm-status">Status</label>
          <select id="bm-status">
            <option value="active_all">Active &amp; Approaching Ceiling</option>
            <option value="all">All Benchmarks</option>
            <option value="retired_all">Saturated / Retired Watchlist</option>
          </select>
        </div>
      </div>
      <p id="bm-count" class="count-note"></p>
      <div id="bm-grid" class="grid"></div>
    </section>

    <section id="panel-md" class="panel" role="tabpanel" aria-labelledby="tab-md">
      <div class="chart-box">
        <h2 style="margin:0 0 4px;font-size:1.05rem;">Terminal-Bench 4.1 Pareto Frontier (Accuracy vs. Blended Cost)</h2>
        <p class="muted" style="margin-bottom:10px;">Models on the dashed green frontier deliver the highest verified CLI resolution rate for their price tier.</p>
        {pareto_svg}
      </div>
      <div class="controls">
        <div class="field" style="max-width:260px;">
          <label for="md-filter">Modality &amp; Weights Filter</label>
          <select id="md-filter">
            <option value="all">All Cohort Models ({len(models)})</option>
            <option value="llm">LLMs &amp; Agents (8)</option>
            <option value="media">Standalone Media &amp; 3D (14)</option>
            <option value="open">Open-Weights / Self-Hostable</option>
            <option value="proprietary">Proprietary Cloud APIs</option>
          </select>
        </div>
      </div>
      <div id="md-grid" class="grid"></div>
    </section>

    <section id="panel-rf" class="panel" role="tabpanel" aria-labelledby="tab-rf">
      <h2 style="margin:0 0 8px;">Saturated &amp; Retired Benchmarks Watchlist</h2>
      <p class="muted" style="margin-bottom:14px;">Ignore these when a model launch slide leads with them — use the modern replacements instead.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Legacy Eval</th><th>Status</th><th>Why Signal Broke</th><th>Use Instead</th></tr></thead>
          <tbody id="rf-retired-body"></tbody>
        </table>
      </div>
      <h2 style="margin:24px 0 8px;">9-Point Marketing Red-Flag Checklist</h2>
      <div id="rf-grid" class="grid"></div>
    </section>
  </main>

  <footer>
    <div class="container">
      Built from validated YAML in <code>data/</code> by <code>scripts/build_web.py</code> · {len(sources)} verified sources tracked · <a href="https://github.com/elyager/evals-in-plain-english" target="_blank" rel="noopener noreferrer">GitHub Repository</a>
    </div>
  </footer>

  <script>
    let DATA = null, BM_BY_ID = {{}}, CAT_BY_ID = {{}};
    const esc = s => String(s ?? "").replace(/[&<>"']/g, m => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}})[m]);

    // Tabs
    document.querySelectorAll('.tab-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('.tab-btn').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
        document.querySelectorAll('.panel').forEach(p => p.classList.toggle('active', p.id === 'panel-' + btn.dataset.tab));
      }});
    }});

    const bmCat = document.getElementById('bm-cat');

    function picksForUseCase(uid) {{
      const best = [], val = [], open = [];
      DATA.models.forEach(m => {{
        const isOpen = m.practical_profile.open_weights.available;
        m.use_case_placement.excels_at.forEach(e => {{
          if (e.use_case_id !== uid) return;
          if (isOpen) open.push(m.display_name);
          else if (e.tier === 'best_in_class' || e.tier === 'top_tier') best.push(m.display_name);
          else if (e.tier === 'strong_value') val.push(m.display_name);
        }});
      }});
      return {{ best, val, open }};
    }}

    function renderUseCases() {{
      const q = document.getElementById('uc-search').value.trim().toLowerCase();
      const ph = document.getElementById('uc-phase').value;
      const dim = document.getElementById('uc-dim').value;
      const rows = DATA.useCases.filter(u => {{
        if (ph !== 'all' && String(u.phase) !== ph) return false;
        if (dim !== 'all' && u.practical_priorities[dim] !== 'critical') return false;
        if (q) {{
          const hay = (u.name + ' ' + u.user_intent_examples.join(' ') + ' ' + u.benchmarks.primary.map(x => BM_BY_ID[x.benchmark_id].name).join(' ')).toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      document.getElementById('uc-count').textContent = `Showing ${{rows.length}} of ${{DATA.useCases.length}} use cases`;
      document.getElementById('uc-grid').innerHTML = rows.map(u => {{
        const picks = picksForUseCase(u.id);
        const dims = [
          ['Reliability', u.practical_priorities.reliability_and_hallucination],
          ['Cost', u.practical_priorities.cost_per_task],
          ['Speed', u.practical_priorities.speed_and_latency],
          ['Open-Weights', u.practical_priorities.open_weights_availability],
          ['Context', u.practical_priorities.effective_context],
        ].map(([k, v]) => `<span class="badge ${{v==='critical'?'b-red':v==='high'?'b-accent':''}}">${{k}}: ${{v}}</span>`).join('');
        const prim = u.benchmarks.primary.map(r => `<li><strong>${{esc(BM_BY_ID[r.benchmark_id].name)}}</strong> — ${{esc(r.why)}}</li>`).join('');
        const ign = u.benchmarks.ignore.map(r => `<li><s>${{esc(BM_BY_ID[r.benchmark_id].name)}}</s> — ${{esc(r.why)}}</li>`).join('');
        const pickHtml = (picks.best.length || picks.val.length || picks.open.length) ? `
          <div class="sec-lbl">Dec 2026 Shortlist</div>
          <div class="meta">
            ${{picks.best.length ? `<span class="badge b-green">Top: ${{esc(picks.best.slice(0,2).join(', '))}}</span>` : ''}}
            ${{picks.val.length ? `<span class="badge b-accent">Value: ${{esc(picks.val.slice(0,2).join(', '))}}</span>` : ''}}
            ${{picks.open.length ? `<span class="badge b-amber">Open: ${{esc(picks.open.slice(0,2).join(', '))}}</span>` : ''}}
          </div>` : '';
        return `<article class="card">
          <div class="meta"><span class="badge ${{u.phase===1?'b-accent':'b-amber'}}">${{u.phase===1?'LLM / Agent':'Media / 3D'}}</span></div>
          <h2>${{esc(u.name)}}</h2>
          <p class="muted">${{esc(u.user_intent_examples[0])}}</p>
          ${{pickHtml}}
          <div class="sec-lbl">Check First (Primary Evals)</div>
          <ul class="compact">${{prim}}</ul>
          ${{ign ? `<div class="sec-lbl">Ignore / Common Trap</div><ul class="compact">${{ign}}</ul>` : ''}}
          <div class="sec-lbl">Practical Dimensions</div>
          <div class="dim-row">${{dims}}</div>
        </article>`;
      }}).join('');
    }}

    function renderBenchmarks() {{
      const q = document.getElementById('bm-search').value.trim().toLowerCase();
      const cat = bmCat.value;
      const st = document.getElementById('bm-status').value;
      const rows = DATA.benchmarks.filter(b => {{
        const s = b.quality_signals.status;
        if (st === 'active_all' && !(s === 'active' || s === 'approaching_ceiling')) return false;
        if (st === 'retired_all' && !(s === 'saturated' || s === 'retired')) return false;
        if (cat !== 'all' && !b.category_ids.includes(cat)) return false;
        if (q) {{
          const hay = (b.name + ' ' + b.plain_english.one_liner + ' ' + b.plain_english.how_it_works).toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      document.getElementById('bm-count').textContent = `Showing ${{rows.length}} of ${{DATA.benchmarks.length}} benchmarks`;
      document.getElementById('bm-grid').innerHTML = rows.map(b => {{
        const qs = b.quality_signals;
        const stCls = qs.status === 'active' ? 'b-green' : qs.status === 'approaching_ceiling' ? 'b-amber' : 'b-red';
        const src = DATA.sources[b.source_id];
        return `<article class="card">
          <div class="meta">
            <span class="badge ${{stCls}}">${{esc(qs.status)}}</span>
            <span class="badge">${{esc(qs.grading_method)}}</span>
            <span class="badge">contam: ${{esc(qs.contamination_risk)}}</span>
            <span class="badge">signal: ${{esc(qs.real_world_signal)}}</span>
          </div>
          <h2><a href="${{esc(b.official_url)}}" target="_blank" rel="noopener noreferrer">${{esc(b.name)}}</a></h2>
          <p class="muted" style="color:var(--text)">${{esc(b.plain_english.one_liner)}}</p>
          <p class="muted"><strong>How it works:</strong> ${{esc(b.plain_english.how_it_works)}}</p>
          <p class="muted"><strong>High score means:</strong> ${{esc(b.plain_english.high_score_means)}}</p>
          <p class="muted"><strong>Watch out:</strong> ${{esc(b.caveats[0])}}</p>
          <p class="muted" style="font-size:0.78rem">Source: <a href="${{esc(src.url)}}" target="_blank" rel="noopener noreferrer">${{esc(src.name)}}</a></p>
        </article>`;
      }}).join('');
    }}

    function renderModels() {{
      const f = document.getElementById('md-filter').value;
      const rows = DATA.models.filter(m => {{
        const open = m.practical_profile.open_weights.available;
        const mod = m.modality || 'llm';
        if (f === 'open' && !open) return false;
        if (f === 'proprietary' && open) return false;
        if (f === 'llm' && mod !== 'llm') return false;
        if (f === 'media' && mod === 'llm') return false;
        return true;
      }});
      document.getElementById('md-grid').innerHTML = rows.map(m => {{
        const pp = m.practical_profile;
        const ow = pp.open_weights;
        const c = pp.cost;
        const mod = (m.modality || 'llm').toUpperCase();
        const priceBadge = (c.input_per_1m_usd !== null && c.output_per_1m_usd !== null)
          ? `<span class="badge mono">$${{c.input_per_1m_usd}} / $${{c.output_per_1m_usd}} per 1M</span>`
          : `<span class="badge">cost tier: ${{esc(c.cost_per_task_tier)}}</span>`;
        const scores = m.scores.map(s => `<li><strong>${{esc(BM_BY_ID[s.benchmark_id].name)}}:</strong> ${{s.value}} (${{esc(s.unit)}} · ${{esc(s.effort_setting || 'default')}}${{s.harness ? ' / ' + esc(s.harness) : ''}})</li>`).join('');
        const excels = m.use_case_placement.excels_at.slice(0, 4).map(e => `<li><strong>${{esc(e.use_case_id)}}</strong> (${{esc(e.tier)}})</li>`).join('');
        return `<article class="card">
          <div class="meta">
            <span class="badge ${{mod==='LLM'?'b-accent':'b-amber'}}">${{esc(mod)}}</span>
            <span class="badge ${{ow.available?'b-green':''}}">${{ow.available ? 'Open: ' + esc(ow.license) : 'Proprietary'}}</span>
            ${{priceBadge}}
            <span class="badge">${{esc(pp.speed.reasoning_wait_profile)}}</span>
          </div>
          <h3>${{esc(m.display_name)}} <span class="muted">(${{esc(m.provider)}})</span></h3>
          <p class="muted">${{esc(m.use_case_placement.summary_verdict)}}</p>
          ${{scores ? `<div class="sec-lbl">Verified Anchor Scores</div><ul class="compact">${{scores}}</ul>` : ''}}
          <div class="sec-lbl">Top Placements</div>
          <ul class="compact">${{excels}}</ul>
        </article>`;
      }}).join('');
    }}

    function renderRedFlags() {{
      const ret = DATA.benchmarks.filter(b => b.quality_signals.status === 'retired' || b.quality_signals.status === 'saturated');
      document.getElementById('rf-retired-body').innerHTML = ret.map(b => {{
        const repl = (b.replaced_by || []).map(id => esc(BM_BY_ID[id].name)).join(', ');
        return `<tr><td><strong>${{esc(b.name)}}</strong></td><td><span class="badge b-red">${{esc(b.quality_signals.status)}}</span></td><td>${{esc(b.plain_english.one_liner)}}</td><td>${{repl || '—'}}</td></tr>`;
      }}).join('');
      document.getElementById('rf-grid').innerHTML = DATA.redFlags.map(([title, desc], i) => `
        <article class="card">
          <h3>${{i + 1}}. ${{esc(title)}}</h3>
          <p class="muted">${{esc(desc)}}</p>
        </article>`).join('');
    }}

    const dataUrl = window.location.pathname.endsWith('/evals') ? '/evals/data.json' : './data.json';
    fetch(dataUrl).then(r => r.json()).then(d => {{
      DATA = d;
      BM_BY_ID = Object.fromEntries(DATA.benchmarks.map(b => [b.id, b]));
      CAT_BY_ID = Object.fromEntries(DATA.categories.map(c => [c.id, c]));
      DATA.categories.forEach(c => {{
        const opt = document.createElement('option');
        opt.value = c.id;
        opt.textContent = (c.phase === 1 ? '[LLM] ' : '[Media] ') + c.name;
        bmCat.appendChild(opt);
      }});
      ['uc-search', 'uc-phase', 'uc-dim'].forEach(id => document.getElementById(id).addEventListener('input', renderUseCases));
      ['bm-search', 'bm-cat', 'bm-status'].forEach(id => document.getElementById(id).addEventListener('input', renderBenchmarks));
      document.getElementById('md-filter').addEventListener('input', renderModels);
      renderUseCases();
      renderBenchmarks();
      renderModels();
      renderRedFlags();
    }});
  </script>
</body>
</html>
"""

    (DIST_DIR / "index.html").write_text(html, encoding="utf-8")
    (DIST_DIR / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    (DIST_DIR / "llms.txt").write_text(
        f"# Evals in Plain English\n\n"
        f"> Plain-English AI benchmark decoder covering {len(benchmarks)} benchmarks ({active_count} active, {retired_count} retired), "
        f"{len(categories)} capability categories, {len(use_cases)} builder use cases, and {len(models)} Dec 2026 baseline models.\n\n"
        f"## Core Guides\n"
        f"- Use-Case Recommendations: guides/use-case-recommendations.md\n"
        f"- Model Intake Cards: guides/model-intake-cards.md\n"
        f"- Benchmarks Cheat Sheet: guides/benchmarks-cheat-sheet.md\n"
        f"- Use-Case Playbook: guides/use-case-playbook.md\n"
        f"- Retired & Saturated Watchlist: guides/retired-evals.md\n",
        encoding="utf-8",
    )
    print(f"Built static web explorer -> {DIST_DIR.relative_to(ROOT)}/index.html ({len(html):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
