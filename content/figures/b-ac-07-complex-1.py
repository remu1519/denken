from figlib import plot, save
import matplotlib.patches as mp
import numpy as np

fig, ax = plot(5.0, 4.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-3.4, 3.4)
ax.set_ylim(-3.0, 3.2)

# 軸
ax.plot([-2.8, 2.8], [0, 0], color="black", lw=0.8, ls=":")
ax.plot([0, 0], [-2.5, 2.5], color="black", lw=0.8, ls=":")
ax.text(2.9, 0.15, "実部", ha="left", va="bottom", fontsize=12)
ax.text(0.15, 2.6, "虚部", ha="left", va="bottom", fontsize=12)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
r = 2.0
for (x, y) in [(r, 0), (0, r), (-r, 0), (0, -r)]:
    ax.add_patch(mp.FancyArrowPatch((0, 0), (x, y), **kw))

ax.text(r, -0.2, "$1$", ha="center", va="top", fontsize=16)
ax.text(-0.2, r, "$j$", ha="right", va="center", fontsize=16)
ax.text(-r, -0.2, "$j^2 = -1$", ha="center", va="top", fontsize=15)
ax.text(0.2, -r, "$j^3 = -j$", ha="left", va="center", fontsize=15)

# 回る向きの弧
arc = dict(arrowstyle="-|>", mutation_scale=14, lw=1.2, color="black")
R = 1.25
for a0 in [0, 90, 180]:
    t0, t1 = np.radians(a0 + 12), np.radians(a0 + 78)
    ax.add_patch(mp.FancyArrowPatch((R * np.cos(t0), R * np.sin(t0)), (R * np.cos(t1), R * np.sin(t1)),
                                    connectionstyle="arc3,rad=0.35", **arc))
ax.text(1.35, 1.35, "×$j$\n90° 回す", ha="left", va="bottom", fontsize=12)
save(fig)
