from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
DATA = ROOT / "figure_source_data"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "xtick.labelsize": 10.5,
    "ytick.labelsize": 10.5,
})

# Figure 2: same case-level values, redrawn with readable/searchable text.
fig, ax = plt.subplots(figsize=(8.0, 2.65))
ax.axis("off")
ax.text(0.5, 1.06, "Candidate replacement: declared mechanism versus observed execution",
        ha="center", va="bottom", fontsize=14, fontweight="bold", transform=ax.transAxes)
cols = ["field\nstatistics", "state\ndiagnosis", "state-specific\ncandidate", "none", "evaluated\ncandidate", "selection"]
rows = ["declared mechanism", "observed execution"]
bottom = ["stats", "state", "candidate", "replacement", "evaluation", "selection"]
left, top, w, h = 0.18, 0.86, 0.13, 0.30
label_w = 0.15
for r, row in enumerate(rows):
    y = top - (r + 1) * h
    ax.add_patch(Rectangle((0.01, y), label_w, h, facecolor="white", edgecolor="#c8d3dc", linewidth=0.8))
    ax.text(0.01 + label_w/2, y+h/2, row, ha="center", va="center", fontsize=11.2)
    for c, col in enumerate(cols):
        x = left + c*w
        ax.add_patch(Rectangle((x, y), w, h, facecolor="#f7f8f9", edgecolor="#c8d3dc", linewidth=0.8))
        txt = col if r == 0 else ["field\nstatistics", "state\ndiagnosis", "state-specific\ncandidate", "replaced by\nrand/1/bin", "evaluated\ncandidate", "selection"][c]
        ax.text(x+w/2, y+h/2, txt, ha="center", va="center", fontsize=11.5,
                color="#b24f4b" if r == 1 and c == 3 else "#202020",
                fontweight="bold" if r == 1 and c == 3 else "normal")
    ax.text(left + r*0, y-0.065, "", transform=ax.transAxes)
for c, lab in enumerate(bottom):
    ax.text(left+c*w+w/2, 0.13, lab, ha="center", va="top", fontsize=11.0)
ax.set_xlim(-0.02, 1.02); ax.set_ylim(0, 1)
fig.tight_layout(pad=0.25)
fig.savefig(FIG/"figure2_candidate_lineage.pdf", bbox_inches="tight", metadata={"Title":"Candidate replacement"})
fig.savefig(FIG/"figure2_candidate_lineage.svg", bbox_inches="tight")
plt.close(fig)

# Figure 4: exact source CSV values; readable text and searchable PDF.
rows=[]
with (DATA/"figure4_instrumentation_cost.csv").open(newline="", encoding="utf-8") as f:
    rows=list(csv.DictReader(f))[:3]
labels=["off", "accepted\nonly", "full\ncandidate"]
rt=[float(r["runtime_ratio"]) for r in rows]
tr=[int(float(r["trace_bytes"])) for r in rows]
colors=["#7d8a94", "#315d7f", "#b34f4b"]
fig, (a, b) = plt.subplots(1, 2, figsize=(8.0, 3.65))
x=range(3)
a.bar(x,rt,color=colors,width=0.62)
a.axhline(1.0,color="#708090",linewidth=0.8,linestyle="--")
a.set_title("a  Runtime overhead", loc="left", fontweight="bold", pad=8)
a.set_ylabel("median runtime ratio")
a.set_xticks(list(x), labels)
a.set_ylim(0, 1.72)
a.grid(axis="y", color="#ccd3d8", linewidth=0.55)
a.set_axisbelow(True)
for i,v in enumerate(rt): a.text(i,v+0.035,f"{v:.3f}x",ha="center",va="bottom",fontsize=10.5)
b.bar(x,tr,color=colors,width=0.62)
b.set_title("b  Serialized trace footprint", loc="left", fontweight="bold", pad=8)
b.set_ylabel("median trace bytes")
b.set_yscale("log")
b.set_xticks(list(x), labels)
b.set_ylim(1, 6e4)
b.grid(axis="y", color="#ccd3d8", linewidth=0.55, which="major")
b.set_axisbelow(True)
for i,v in enumerate(tr): b.text(i,v*1.28,f"{v:,}",ha="center",va="bottom",fontsize=10.5)
for ax in (a,b):
    ax.tick_params(axis="both", which="major", labelsize=10.5)
    for spine in ["top","right"]: ax.spines[spine].set_visible(False)
fig.tight_layout(w_pad=2.2, pad=0.5)
fig.savefig(FIG/"figure4_instrumentation_cost.pdf", bbox_inches="tight", metadata={"Title":"Instrumentation cost"})
fig.savefig(FIG/"figure4_instrumentation_cost.svg", bbox_inches="tight")
plt.close(fig)
print("generated", FIG/"figure2_candidate_lineage.pdf")
print("generated", FIG/"figure4_instrumentation_cost.pdf")

