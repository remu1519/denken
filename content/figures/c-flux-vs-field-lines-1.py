from figlib import plot, save
import numpy as np
import matplotlib.patches as pa

fig, ax = plot(5.6, 3.4)
ax.set_aspect("equal")
ax.axis("off")
R, L = 0.6, 1.2
for cx, n, title, bound in [(-2.4, 12, "真空", False), (2.4, 6, "比誘電率 2", True)]:
    if bound:
        ax.add_patch(pa.Circle((cx, 0), 1.95, color="0.88", zorder=0))
    ax.add_patch(pa.Circle((cx, 0), R, fill=False, lw=1.8, zorder=3))
    ax.text(cx, 0, "$+Q$", ha="center", va="center", fontsize=14, zorder=4)
    for k in range(n):
        t = 2 * np.pi * k / n + np.pi / 12
        ax.annotate("", xy=(cx + (R + L) * np.cos(t), (R + L) * np.sin(t)),
                    xytext=(cx + (R + 0.3) * np.cos(t), (R + 0.3) * np.sin(t)),
                    arrowprops=dict(arrowstyle="-|>", lw=1.3, color="black"), zorder=2)
    if bound:
        for k in range(6):
            t = 2 * np.pi * k / 6 + np.pi / 4
            ax.text(cx + (R + 0.2) * np.cos(t), (R + 0.2) * np.sin(t), "$-$",
                    ha="center", va="center", fontsize=13, zorder=4)
    ax.text(cx, -2.1, title + f"\n電気力線 {n} 本", ha="center", va="top", fontsize=12)
ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-3.0, 2.1)
save(fig)
