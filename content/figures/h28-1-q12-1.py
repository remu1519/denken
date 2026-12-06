from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle

fig, ax = plot(5.0, 4.6)
for x in [-1.6, -0.6, 0.4, 1.4, 2.4]:
    for y in [-1.4, -0.4, 0.6, 1.6]:
        if (x, y) in [(-0.6, -0.4), (-0.6, 0.6), (0.4, -0.4)]:
            continue
        ax.text(x + 0.5, y, "×", ha="center", va="center", fontsize=12, color="0.55")
ax.text(-1.45, 2.25, "真上から見る、$B$ は紙面の奥向き", fontsize=12, va="center")
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(1 + np.cos(th), np.sin(th), color="black", lw=1.4, ls="--")
ax.add_patch(Circle((0, 0), 0.13, fc="black"))
ax.text(-0.25, -0.05, "電子", ha="right", va="center", fontsize=13)
ax.annotate("", xy=(0, 1.15), xytext=(0, 0.13),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2))
ax.text(-0.15, 1.05, "$v$ 前方", ha="right", va="center", fontsize=13)
ax.annotate("", xy=(0.95, 0), xytext=(0.13, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.8))
ax.text(0.5, -0.25, "$F$ 右方向", ha="center", va="top", fontsize=13)
ax.text(1.0, 1.2, "円運動", ha="center", va="bottom", fontsize=13)
ax.set_xlim(-1.6, 3.0)
ax.set_ylim(-1.7, 2.5)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
