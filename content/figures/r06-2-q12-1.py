from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle

fig, ax = plot(5.6, 4.4)
d = 2.6
ax.plot([-0.4, 5.2], [0, 0], color="black", lw=2.4)
ax.plot([-0.4, 5.2], [d, d], color="black", lw=2.4)
ax.text(5.25, d, "陽極", va="center", fontsize=13)
ax.text(5.25, 0, "陰極", va="center", fontsize=13)
for x in [0.9, 2.3, 3.7]:
    for y in [0.55, 1.75]:
        ax.text(x, y, "×", ha="center", va="center", fontsize=14, color="0.5")
ax.annotate("", xy=(4.75, 0.35), xytext=(4.75, 2.25),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.text(4.85, 1.3, "$E$\n$-y$ 向き", va="center", fontsize=12)
ax.text(-0.35, 2.25, "$B$ は奥向き、$-z$", fontsize=12)
r = 0.45
t = np.linspace(0, 3 * np.pi, 300)
ax.plot(r * (t - np.sin(t)), r * (1 - np.cos(t)), color="black", lw=1.2, ls="--")
ax.add_patch(Circle((0, 0), 0.1, fc="black", zorder=3))
ax.text(0, -0.15, "P", ha="center", va="top", fontsize=13)
ax.annotate("", xy=(0, 0.95), xytext=(0, 0.1),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2))
ax.text(-0.1, 0.75, "$v$", ha="right", fontsize=14)
ax.annotate("", xy=(0.85, 0.05), xytext=(0.1, 0.05),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.8))
ax.text(0.95, -0.05, "$F$", fontsize=14, va="top")
ax.set_xlim(-0.5, 6.1)
ax.set_ylim(-0.6, 2.9)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
