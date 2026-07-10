"""Regenerate paper Figures 5-8 from results/*.json (run 20260512_042156_9f12c0)
and compose a corrected-figures DOCX for updating the manuscript."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

REPO = Path("/Users/spriyad/Developer/ai-application-space/rag-evaluation-harness")
OUT = REPO / "docs" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

compliance = json.load(open(REPO / "results/compliance_metrics.json"))
retrieval = json.load(open(REPO / "results/retrieval_metrics.json"))
generation = json.load(open(REPO / "results/generation_metrics.json"))
cost = json.load(open(REPO / "results/cost_metrics.json"))

SYSTEMS = [
    ("bm25", "BM25"),
    ("dense", "Dense RAG"),
    ("self_rag", "Self-RAG"),
    ("crag", "CRAG"),
    ("agentic_loop1", "Proposed"),
]
BASE = "#647fa8"   # receding slate for baselines
HERO = "#2a78d6"   # accent, proposed system only
INK = "#141c28"
INK2 = "#4b5665"
MUTED = "#8b95a3"
GRID = "#e3e7ed"
CEIL = "#ec835a"

rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK2,
    "xtick.color": INK2,
    "ytick.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "svg.fonttype": "none",
})

def barh_panel(ax, values, cis=None, xlim=(0, 1), title="", subtitle="",
               fmt="{:.2f}", ceiling=None, xticks=None):
    labels = [lbl for _, lbl in SYSTEMS]
    y = list(range(len(labels)))[::-1]
    colors = [BASE] * (len(labels) - 1) + [HERO]
    ax.barh(y, values, height=0.52, color=colors, zorder=3)
    if cis:
        for yi, (lo, hi) in zip(y, cis):
            ax.plot([lo, hi], [yi, yi], color=INK2, lw=1.1, zorder=4,
                    solid_capstyle="butt")
            for xv in (lo, hi):
                ax.plot([xv, xv], [yi - 0.13, yi + 0.13], color=INK2, lw=1.1, zorder=4)
    span = xlim[1] - xlim[0]
    for yi, v, lbl in zip(y, values, labels):
        ref = max(v, cis[y.index(yi)][1] if cis else v) if cis else v
        ax.text(ref + span * 0.025, yi, fmt.format(v),
                va="center", ha="left", fontsize=8.5,
                color=HERO if lbl == "Proposed" else INK2,
                fontweight="bold" if lbl == "Proposed" else "normal")
    if ceiling is not None:
        ax.axvline(ceiling, color=CEIL, lw=1.1, ls=(0, (4, 3)), zorder=2)
        ax.text(ceiling, len(labels) - 0.35, f" ceiling {ceiling:.2f}",
                fontsize=7.5, color=CEIL, ha="left", va="bottom")
    ax.set_yticks(y, labels, fontsize=9)
    for yi, lbl in zip(y, labels):
        if lbl == "Proposed":
            ax.get_yticklabels()[y.index(yi)].set_fontweight("bold")
    ax.set_xlim(*xlim)
    if xticks is not None:
        ax.set_xticks(xticks)
    ax.xaxis.grid(True, color=GRID, lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", labelsize=8)
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold", color=INK, pad=10)
    if subtitle:
        ax.text(0, 1.015, subtitle, transform=ax.transAxes, fontsize=7.8,
                color=MUTED, va="bottom")

def metric(dic, key, sub):
    m = dic[key][sub] if sub else dic[key]
    return m["mean"], tuple(m["ci95"])

# ---------------- Figure 5: compliance-specific safety metrics ----------------
fig, axes = plt.subplots(2, 2, figsize=(9.2, 6.4))
panels = [
    ("supersession_detection_rate", "Supersession Detection Rate", "higher is better", axes[0][0]),
    ("jurisdiction_mismatch_rate", "Jurisdiction Mismatch Rate", "lower is better", axes[0][1]),
    ("unsupported_assertion_rate", "Unsupported Assertion Rate", "lower is better", axes[1][0]),
    ("abstention_precision", "Abstention Precision", "higher is better", axes[1][1]),
]
for key, title, sub, ax in panels:
    vals, cis = [], []
    for sk, _ in SYSTEMS:
        m = compliance[key][sk]
        vals.append(m["mean"]); cis.append(tuple(m["ci95"]))
    barh_panel(ax, vals, cis, xlim=(0, 1), title=title, subtitle=sub,
               xticks=[0, 0.25, 0.5, 0.75, 1.0])
fig.suptitle("Compliance-specific safety metrics — 95% bootstrap confidence intervals",
             x=0.02, ha="left", fontsize=11, fontweight="bold", color=INK)
fig.text(0.02, 0.005, "Run 20260512_042156_9f12c0 · Proposed system shown at the 1-loop setting; "
         "the 3-loop setting is statistically indistinguishable.", fontsize=7.5, color=MUTED)
fig.tight_layout(rect=(0, 0.02, 1, 0.95))
fig.savefig(OUT / "fig5_compliance_safety.png", dpi=220)
plt.close(fig)

# ---------------- Figure 6: retrieval metrics ----------------
fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
spec = [
    ("precision@5", "Precision@5", (0, 0.25), 0.20, [0, 0.05, 0.10, 0.15, 0.20, 0.25]),
    ("recall@5", "Recall@5", (0, 1), None, [0, 0.25, 0.5, 0.75, 1.0]),
    ("ndcg@5", "nDCG@5", (0, 1), None, [0, 0.25, 0.5, 0.75, 1.0]),
]
for (key, title, xlim, ceil, ticks), ax in zip(spec, axes):
    vals, cis = [], []
    for sk, _ in SYSTEMS:
        m = retrieval["per_system"][sk][key]
        vals.append(m["mean"]); cis.append(tuple(m["ci95"]))
    barh_panel(ax, vals, cis, xlim=xlim, title=title, ceiling=ceil, xticks=ticks)
fig.suptitle("Retrieval performance metrics at k = 5 — 95% bootstrap confidence intervals",
             x=0.02, ha="left", fontsize=11, fontweight="bold", color=INK)
fig.text(0.02, 0.01, "n = 59 probes with non-empty gold sets per system · sparse gold design "
         "(1–2 relevant clauses per probe) imposes a mathematical Precision@5 ceiling of 0.20.",
         fontsize=7.5, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 0.9))
fig.savefig(OUT / "fig6_retrieval.png", dpi=220)
plt.close(fig)

# ---------------- Figure 7: generation quality ----------------
fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
for (key, title), ax in zip(
    [("faithfulness", "Faithfulness"), ("context_precision", "Context Precision"),
     ("answer_relevance", "Answer Relevance")], axes):
    vals, cis = [], []
    for sk, _ in SYSTEMS:
        m = generation["per_system"][sk][key]
        vals.append(m["mean"]); cis.append(tuple(m["ci95"]))
    barh_panel(ax, vals, cis, xlim=(0, 1), title=title, xticks=[0, 0.25, 0.5, 0.75, 1.0])
fig.suptitle("Generation quality metrics (Haiku-as-judge) — 95% bootstrap confidence intervals",
             x=0.02, ha="left", fontsize=11, fontweight="bold", color=INK)
fig.text(0.02, 0.01, "Hand-rolled RAGAS-style rubrics (documented deviation) · abstention answers excluded · "
         "near-ceiling Faithfulness suggests limited judge discrimination on legal corpora.",
         fontsize=7.5, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 0.9))
fig.savefig(OUT / "fig7_generation.png", dpi=220)
plt.close(fig)

# ---------------- Figure 8: latency and token cost ----------------
fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.4))
labels = [lbl for _, lbl in SYSTEMS]
y = list(range(len(labels)))[::-1]
colors = [BASE] * (len(labels) - 1) + [HERO]

ax = axes[0]
med = [cost["per_system"][sk]["latency_s_median"] for sk, _ in SYSTEMS]
p25 = [cost["per_system"][sk]["latency_s_p25"] for sk, _ in SYSTEMS]
ax.barh([yi + 0.19 for yi in y], med, height=0.34, color=colors, alpha=0.32, zorder=3)
ax.barh([yi - 0.19 for yi in y], p25, height=0.34, color=colors, zorder=3)
for yi, mv, pv, lbl in zip(y, med, p25, labels):
    hero = lbl == "Proposed"
    ax.text(mv + 0.35, yi + 0.19, f"{mv:.2f}", va="center", fontsize=7.8, color=MUTED)
    ax.text(pv + 0.35, yi - 0.19, f"{pv:.2f}", va="center", fontsize=8.2,
            color=HERO if hero else INK2, fontweight="bold" if hero else "normal")
ax.set_yticks(y, labels, fontsize=9)
ax.get_yticklabels()[-1].set_fontweight("bold")
ax.set_xlim(0, 20)
ax.set_xlabel("seconds per query", fontsize=8)
ax.xaxis.grid(True, color=GRID, lw=0.7)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", labelsize=8)
ax.set_title("Per-query latency", loc="left", fontsize=10, fontweight="bold", pad=10)
ax.text(0, 1.015, "solid = p25 (retry-clean) · faded = median (retry-backoff-affected)",
        transform=ax.transAxes, fontsize=7.8, color=MUTED, va="bottom")

ax = axes[1]
tok = [cost["per_system"][sk]["tokens_total_median"] for sk, _ in SYSTEMS]
ax.barh(y, tok, height=0.52, color=colors, zorder=3)
for yi, v, lbl in zip(y, tok, labels):
    hero = lbl == "Proposed"
    ax.text(v + 90, yi, f"{int(v):,}", va="center", fontsize=8.5,
            color=HERO if hero else INK2, fontweight="bold" if hero else "normal")
ax.set_yticks(y, labels, fontsize=9)
ax.get_yticklabels()[-1].set_fontweight("bold")
ax.set_xlim(0, 6200)
ax.set_xlabel("median tokens per query (input + output)", fontsize=8)
ax.xaxis.grid(True, color=GRID, lw=0.7)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", labelsize=8)
ax.set_title("Per-query token cost", loc="left", fontsize=10, fontweight="bold", pad=10)

fig.suptitle("Latency and token cost across baseline and proposed architectures",
             x=0.02, ha="left", fontsize=11, fontweight="bold", color=INK)
fig.text(0.02, 0.01, "Baseline medians are inflated by SDK retry-backoff during rate-limit bursts on a fresh "
         "API tier; p25 is the cleaner estimate of intrinsic latency. The durable efficiency claim is token cost.",
         fontsize=7.5, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 0.9))
fig.savefig(OUT / "fig8_cost.png", dpi=220)
plt.close(fig)

print("figures written:", sorted(p.name for p in OUT.glob("*.png")))

# ---------------- DOCX ----------------
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(10.5)

def para(text, bold=False, size=None, color=None, space_after=6, italic=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    p.paragraph_format.space_after = Pt(space_after)
    return p

para("Corrected Results Figures for the Manuscript", bold=True, size=17)
para("Agentic Retrieval-Augmented Generation for Verifiable Regulatory Compliance "
     "in Urban Cyber-Physical Systems", italic=True, size=11, color="4B5665")
para("Prepared 2026-07-10 · Priyad & Karthick · York St John University", size=9, color="8B95A3", space_after=14)

para("Purpose. Figures 5–8 in the current draft carry values from the pre-run simulated "
     "evaluation and contradict the manuscript's own Tables 4–7 (e.g. the simulated figure shows "
     "supersession detection of 0.83 with baselines at 0.00–0.14, whereas the empirical Table 4 "
     "reports 0.88 against baselines of 0.42–0.61). The replacement figures below are generated "
     "directly from the empirical run outputs (results/*.json, run 20260512_042156_9f12c0, seed "
     "20260512), so every figure now agrees with its table. Proposed captions and the call-out "
     "corrections needed in the surrounding text are listed with each figure, followed by a "
     "consolidated correction table.", space_after=14)

figures = [
    ("fig5_compliance_safety.png",
     "Figure 5 (replacement)",
     "Fig. 5  Compliance-specific safety metrics with 95% bootstrap confidence intervals. "
     "The proposed verification-first architecture separates decisively on supersession detection "
     "(0.88, CI 0.76–0.97, vs 0.42–0.61 for baselines); jurisdiction mismatch remains uniformly low "
     "(0.03–0.05) across all systems, reflecting the constrained single-jurisdiction European corpus.",
     ["Replaces the current Figure 5 (captioned “Compliance specific safety Metrics Verdict "
      "Accuracy”, which shows simulated values: 0.83 supersession, 0.05 jurisdiction, 0.07 "
      "unsupported assertion).",
      "Section 5.3.2 currently states compliance results are “presented in Figure 7” — "
      "change the call-out to Figure 5 (and Table 4).",
      "Abstention Precision now shows empirical values for BM25 (0.64) and Dense RAG (0.71); the "
      "simulated figure marked these n/a."]),
    ("fig6_retrieval.png",
     "Figure 6 (replacement)",
     "Fig. 6  Retrieval performance metrics at k = 5 with 95% bootstrap confidence intervals. "
     "The sparse gold-set design (one to two relevant clauses per probe) imposes a mathematical "
     "Precision@5 ceiling of 0.20; the separation attributable to verification-first retrieval "
     "appears in nDCG@5 (0.75 vs 0.53–0.59).",
     ["Replaces the current Figure 6, which duplicates Figure 5's caption and shows simulated "
      "grouped bars (Precision@5 of 0.61–0.85 — impossible under the 0.20 ceiling).",
      "Section 5.3.3 currently cites “Table 3 and Figure 2” — change to Table 5 and "
      "Figure 6 (Table 3 is the Critic validation; Figure 2 is the workflow diagram)."]),
    ("fig7_generation.png",
     "Figure 7 (replacement)",
     "Fig. 7  Generation quality metrics evaluated with Haiku-as-judge, 95% bootstrap confidence "
     "intervals. Faithfulness is near-ceiling for all systems; the values should be read as bounded "
     "estimates given limited judge discrimination on legal corpora.",
     ["Replaces the current Figure 7 (simulated values 0.60–0.90; the empirical Faithfulness ranges "
      "0.95–1.00 with much tighter spread).",
      "Section 5.3.4 currently cites “Table 4” for generation quality — change to "
      "Table 6."]),
    ("fig8_cost.png",
     "Figure 8 (replacement)",
     "Fig. 8  Latency and token cost across baseline and proposed architectures. Solid bars report "
     "p25 (retry-clean) latency; faded bars report medians, which were inflated by SDK retry-backoff "
     "during rate-limit bursts on baseline execution. Median token consumption is reported per query "
     "(input + output).",
     ["Replaces the current Figure 8. Values are unchanged in substance but are now generated from "
      "cost_metrics.json rather than a mock-up, and the median/p25 distinction is encoded in the "
      "marks rather than a footnote.",
      "Keep the accompanying caveat: a pure sparse retriever (BM25) appearing slower than the full "
      "verification pipeline indicates latency is dominated by generation and API conditions, not "
      "intrinsic system cost. The durable efficiency claim is token cost (3,488 vs CRAG's 5,352)."]),
]

for png, heading, caption, notes in figures:
    doc.add_page_break() if png != "fig5_compliance_safety.png" else None
    para(heading, bold=True, size=13, space_after=4)
    doc.add_picture(str(OUT / png), width=Inches(6.4))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    para(caption, size=9.5, color="4B5665", space_after=8)
    para("Required edits when inserting this figure:", bold=True, size=10, space_after=2)
    for n in notes:
        p = doc.add_paragraph(n, style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs: r.font.size = Pt(9.5)

doc.add_page_break()
para("Consolidated correction table", bold=True, size=13, space_after=6)
rows = [
    ("Location", "Currently reads", "Correction"),
    ("§5.3.2, opening line", "“Compliance-specific evaluation results are presented in Figure 7”",
     "“…presented in Figure 5 and Table 4”"),
    ("Figure 5 caption", "“Compliance specific safety Metrics Verdict Accuracy” (duplicated on Fig. 6)",
     "Use the Fig. 5 caption proposed above"),
    ("Figure 6 caption", "Identical to Figure 5's caption; figure sits in the retrieval subsection",
     "Use the Fig. 6 caption proposed above"),
    ("§5.3.3, first line", "“presented in Table 3 and Figure 2”",
     "“presented in Table 5 and Figure 6”"),
    ("§5.3.4, first line", "“The generation quality evaluation presented in Table 4”",
     "“…presented in Table 6 and Figure 7”"),
    ("Figure 4 caption", "“Critic Verdict Accuracy .” (stray space before full stop)",
     "“Critic Agent standalone verdict accuracy (n = 30).”"),
    ("Table 4, Proposed row", "Unsupported Assertion Rate 0.55 [0.46–0.65]",
     "0.54 [0.44–0.63] at the 1-loop setting reported everywhere else (the 3-loop value is "
     "0.56 [0.46–0.65]; the printed 0.55 matches neither row)"),
    ("Table 5, n column", "n varies per system (59, 57, 59, 57, 60)",
     "Retrieval metrics were computed over the same 59 gold-set probes for every system; state n = 59 "
     "uniformly (the varying figures are executed-query counts, which belong to Table 7)"),
    ("Figures 5–8 footnotes", "“Simulated results, n=60 probe queries (18 supersession traps)…”",
     "Delete — the replacement figures are empirical (78 probes: 34 traps, 26 in-scope, 18 abstention)"),
]
table = doc.add_table(rows=len(rows), cols=3)
table.style = "Table Grid"
for i, (a, b, c) in enumerate(rows):
    for j, txt in enumerate((a, b, c)):
        cell = table.cell(i, j)
        cell.text = txt
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(9)
                if i == 0: r.bold = True

para("", space_after=2)
para("Provenance. All values in the replacement figures are read programmatically from "
     "results/compliance_metrics.json, results/retrieval_metrics.json, results/generation_metrics.json "
     "and results/cost_metrics.json in the rag-evaluation-harness repository "
     "(github.com/spriyads-vault/rag-evaluation-harness, run 20260512_042156_9f12c0). The generation "
     "script is docs/figures/make_corrected_figures.py; PNG sources sit alongside it in docs/figures/.",
     size=9, color="8B95A3")

docx_path = REPO / "docs" / "corrected_results_figures.docx"
doc.save(docx_path)
print("docx written:", docx_path)
