from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.0, 5.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-3.3, 3.3)
ax.set_ylim(-3.3, 3.3)

R = 0.35
for k in range(12):
    th = 2 * np.pi * k / 12
    u = np.array([np.cos(th), np.sin(th)])
    ax.add_patch(mp.FancyArrowPatch(R * u, 3.0 * u, arrowstyle="-|>", mutation_scale=14, color="black", lw=1.2))
for r, ls in ((1.0, "--"), (2.0, "--")):
    ax.add_patch(mp.Circle((0, 0), r, fill=False, color="black", lw=1.0, ls=ls))
ax.add_patch(mp.Circle((0, 0), R, facecolor="white", edgecolor="black", lw=1.8, zorder=3))
ax.text(0, -0.02, "+", ha="center", va="center", fontsize=18, zorder=4)
ax.text(0.72, -0.38, "$r$", fontsize=16, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
ax.text(1.72, -0.75, "$2r$", fontsize=16, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
ax.text(0, 3.15, "同じ本数が 4 倍の面積に広がる", ha="center", va="bottom", fontsize=13)
save(fig)
