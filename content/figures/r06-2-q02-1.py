from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle

fig, ax = plot(4.6, 4.0)
ax.add_patch(Circle((0, 0), 1, facecolor="0.8", edgecolor="black", lw=1.6))
for th in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    c, s = np.cos(th), np.sin(th)
    ax.annotate("", xy=(2.3 * c, 2.3 * s), xytext=(1.05 * c, 1.05 * s),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(0, 0.15, "$+Q$", ha="center", fontsize=16)
ax.plot([0, 0.71], [0, -0.71], color="black", lw=1.2)
ax.text(0.42, -0.25, "$R$", fontsize=15)
ax.text(0, -2.75, "電気力線は無限遠まで伸びる", ha="center", fontsize=13)
ax.text(0, 2.5, "表面の電位 $V = \\dfrac{Q}{4\\pi\\varepsilon_0 R}$", ha="center", fontsize=14)
ax.set_xlim(-2.8, 2.8)
ax.set_ylim(-3.0, 3.0)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
