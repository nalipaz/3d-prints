"""Draws the 'what to measure' sheet. Schematic only: shapes are not to scale.

Run:  .venv/bin/python cad/measure_guide.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle, FancyArrowPatch

OUT = Path(__file__).resolve().parent.parent / "out"
INK, DIM, FILL, HOT = "#1f2933", "#c2410c", "#e5e7eb", "#2563eb"


def dim(ax, a, b, label, off=(0, 0), ha="center", va="center"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<->", mutation_scale=12, color=DIM, lw=1.6))
    mx, my = (a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]
    ax.text(mx, my, label, color=DIM, fontsize=15, fontweight="bold", ha=ha, va=va)


fig, axs = plt.subplots(1, 3, figsize=(15, 6.2), dpi=130)
for ax, t in zip(axs, ["Screen, from the side", "Screen, from the back", "Hygrometer"]):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=14, color=INK, pad=10)

# ---- side view (screen leaning back, front on the left)
ax = axs[0]
ax.add_patch(Polygon([(20, 18), (32, 18), (50, 78), (38, 78)], closed=True, fc=FILL, ec=INK, lw=2))
ax.plot([20.9, 36.5], [21, 73], color=HOT, lw=4, solid_capstyle="butt")           # lit display
ax.text(12, 50, "display", color=HOT, fontsize=11, rotation=73, ha="center", va="center")
ax.add_patch(Polygon([(33, 28), (52, 22), (56, 30), (37, 40)], closed=True, fc="#9ca3af", ec=INK, lw=1.5))
ax.text(60, 27, "swivel arm", fontsize=11, color=INK, va="center")
ax.add_patch(Rectangle((0, 0), 80, 4, fc="#9ca3af", ec=INK, lw=1.5))
ax.text(40, -4, "shelf / printer base", fontsize=11, color=INK, ha="center")
dim(ax, (20, 14.5), (32, 14.5), "A", off=(-9.5, 0))
dim(ax, (16.5, 18), (17.4, 21.2), "C", off=(-3.5, 0))
dim(ax, (31, 4), (31, 13), "F", off=(3.5, 0))
dim(ax, (40, 18), (40, 26), "E", off=(3, 0))
ax.set_xlim(-2, 84); ax.set_ylim(-8, 84)

# ---- back view
ax = axs[1]
ax.add_patch(Rectangle((5, 18), 90, 60, fc=FILL, ec=INK, lw=2))
ax.add_patch(Rectangle((52, 22), 26, 16, fc="#9ca3af", ec=INK, lw=1.5))
ax.text(65, 30, "arm", fontsize=11, ha="center", va="center", color=INK)
dim(ax, (5, 82), (95, 82), "B", off=(0, 3.5))
dim(ax, (5, 12), (52, 12), "D1", off=(0, -4))
dim(ax, (78, 12), (95, 12), "D2", off=(0, -4))
ax.set_xlim(0, 100); ax.set_ylim(-8, 90)

# ---- hygrometer (front and side)
ax = axs[2]
ax.add_patch(Circle((28, 45), 24, fc="#111827", ec=INK, lw=2))
ax.add_patch(Circle((28, 45), 18, fc="#d1d5db", ec=INK, lw=1))
dim(ax, (4, 14), (52, 14), "H", off=(0, -4))
ax.add_patch(Rectangle((70, 21), 5, 48, fc="#111827", ec=INK, lw=2))     # bezel
ax.add_patch(Rectangle((75, 25), 16, 40, fc=FILL, ec=INK, lw=2))         # body
dim(ax, (96, 25), (96, 65), "G", off=(4, 0))
dim(ax, (75, 19), (91, 19), "J", off=(0, -4))
dim(ax, (70, 74), (75, 74), "K", off=(0, 4))
ax.text(72.5, 80.5, "bezel", fontsize=10, ha="center", color=INK)
ax.text(83, 45, "body", fontsize=10, ha="center", color=INK)
ax.set_xlim(0, 104); ax.set_ylim(-8, 90)

fig.suptitle("A1 hygrometer mount: what to measure (sketch, not to scale)", fontsize=16, color=INK)
fig.tight_layout()
OUT.mkdir(exist_ok=True)
fig.savefig(OUT / "measure-guide.png", facecolor="white")
print(OUT / "measure-guide.png")
