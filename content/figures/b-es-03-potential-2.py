from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.0, 5.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-3.4, 3.4)
ax.set_ylim(-3.4, 3.4)

R = 0.3
for k in range(8):
    th = 2 * np.pi * k / 8
    u = np.array([np.cos(th), np.sin(th)])
    ax.add_patch(mp.FancyArrowPatch(R * u, 3.25 * u, arrowstyle="-|>", mutation_scale=14, color="black", lw=1.2))
for r, v in ((1.0, "30 V"), (1.5, "20 V"), (3.0, "10 V")):
    ax.add_patch(mp.Circle((0, 0), r, fill=False, color="black", lw=1.1, ls="--"))
    th = np.deg2rad(-22.5 if r == 1.0 else 22.5)
    ax.text(r * np.cos(th), r * np.sin(th), v, fontsize=12, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=1), zorder=2)
ax.add_patch(mp.Circle((0, 0), R, facecolor="white", edgecolor="black", lw=1.8, zorder=3))
ax.text(0, -0.02, "+", ha="center", va="center", fontsize=18, zorder=4)
save(fig)
