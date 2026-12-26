"""Figure 3: one period of rationed checking (schematic, no data). Usage: python make_figure3_schedule_v2.py outdir"""
import sys, os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(7.2, 3.5)); ax.set_xlim(0, 100); ax.set_ylim(0, 50); ax.axis("off")
OWN, INP, OUT = ("#eef1f5", "#5b6675"), ("#e3eefb", "#2a78d6"), ("#fdecea", "#b3372b")


def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=c[0], ec=c[1], lw=1.2))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8, color="#222222", linespacing=1.35)


def arrow(p, q, t=None, tx=0, ty=0, ha="center"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#444444", lw=1.1, shrinkA=0, shrinkB=0))
    if t: ax.text((p[0] + q[0]) / 2 + tx, (p[1] + q[1]) / 2 + ty, t, fontsize=8, ha=ha, va="center", color="#222222")


box(1, 33, 25, 13, "Aging table of every agent:\ncustomers newly overdue\nby two periods or more", OWN)
box(37, 33, 25, 13, "Update the score U\nof every agent\n(Eq. 6)", OWN)
box(73, 33, 26, 13, "Open the inputs of the\nagent with the highest U\n(one unit)", INP)
box(73, 11, 26, 13, "Model extracts claims of\npayment; program compares\nthem with the postings", INP)
box(37, 11, 25, 13, "Ask the customers\nconcerned\n(one unit)", INP)
box(1, 11, 25, 13, "Alarm to the owner:\nthe books are wrong", OUT)
arrow((26, 39.5), (37, 39.5)); arrow((62, 39.5), (73, 39.5)); arrow((86, 33), (86, 24))
arrow((73, 17.5), (62, 17.5), "mismatch", 0, 2.6); arrow((37, 17.5), (26, 17.5), "confirmed", 0, 2.6)
arrow((75, 24), (60, 33), "no mismatch:\nU × (1 − s)", -5.5, -.6, "right")
for x, c, t in ((1, OWN, "what the owner already sees"), (41, INP, "evidence the agent does not control"), (86, OUT, "result")):
    ax.add_patch(FancyBboxPatch((x, 2), 3, 3, boxstyle="round,pad=0,rounding_size=.5", fc=c[0], ec=c[1], lw=1)); ax.text(x + 4.2, 3.5, t, fontsize=7.5, va="center", color="#333333")
fig.subplots_adjust(0, 0, 1, 1)
[fig.savefig(os.path.join(sys.argv[1], "Figure_3_schedule_v2." + e), dpi=300) for e in ("pdf", "png")]
