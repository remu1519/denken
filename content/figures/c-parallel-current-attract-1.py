from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle

fig, ax = plot(5.0, 3.6)
ax.set_aspect("equal")
ax.axis("off")

# 同じ向きの2本の電流が作る磁力線: ln(r1 r2) の等高線
x = np.linspace(-3.2, 3.2, 500)
y = np.linspace(-2.3, 2.3, 400)
X, Y = np.meshgrid(x, y)
d = 1.0
psi = np.log(np.hypot(X + d, Y)) + np.log(np.hypot(X - d, Y))
levels = np.log(np.array([0.25, 0.5, 0.8, 1.0, 1.4, 2.2, 3.4, 5.0]))
ax.contour(X, Y, psi, levels=levels, colors="black", linewidths=1.0, linestyles="solid")

for xc in (-d, d):
    ax.add_patch(Circle((xc, 0), 0.16, color="white", zorder=3))
    ax.add_patch(Circle((xc, 0), 0.16, fill=False, lw=1.6, color="black", zorder=4))
    r = 0.16 / np.sqrt(2)
    ax.plot([xc - r, xc + r], [-r, r], color="black", lw=1.3, zorder=5)
    ax.plot([xc - r, xc + r], [r, -r], color="black", lw=1.3, zorder=5)

ax.text(0, 0, "打ち消して\n疎", ha="center", va="center", fontsize=11,
        bbox=dict(fc="white", ec="none", pad=1), zorder=6)
ax.text(3.05, 0, "強め合って\n密", ha="center", va="center", fontsize=11,
        bbox=dict(fc="white", ec="none", pad=1))
save(fig)
