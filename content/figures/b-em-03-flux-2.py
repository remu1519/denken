from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.6, 3.8)
ax.set_aspect("equal")
ax.axis("off")

# 鉄片
ax.add_patch(mp.Rectangle((-1.0, -0.5), 2.0, 1.0, fc="0.85", ec="black", lw=1.6, zorder=1))
ax.text(0, 0, "鉄", ha="center", va="center", fontsize=13, zorder=4)

x = np.linspace(-3.0, 3.0, 400)
bump = np.exp(-(x / 1.15) ** 6)
# (遠くでの高さ, 鉄の付近での高さ)
lines = [(0.45, 0.22), (1.05, 0.38), (1.75, 0.9)]
for y0, y1 in lines:
    for s in (1, -1):
        y = s * (y0 + (y1 - y0) * bump)
        ax.plot(x, y, color="black", lw=1.2, zorder=2)
        ax.annotate("", xy=(3.0, y[-1]), xytext=(2.8, y[-1]),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=14))

ax.text(0, 2.2, "磁束は透磁率の大きい鉄に集まる", ha="center", fontsize=13)
ax.set_xlim(-3.2, 3.3)
ax.set_ylim(-2.1, 2.5)
save(fig)
