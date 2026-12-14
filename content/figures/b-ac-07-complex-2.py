from figlib import plot, save
import matplotlib.patches as mp
import numpy as np

fig, ax = plot(5.0, 4.2)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.9, 5.6)
ax.set_ylim(-1.0, 4.8)

ax.plot([-0.5, 4.6], [0, 0], color="black", lw=0.8, ls=":")
ax.plot([0, 0], [-0.5, 4.5], color="black", lw=0.8, ls=":")
ax.text(4.7, 0, "実部", ha="left", va="center", fontsize=12)
ax.text(0, 4.6, "虚部", ha="center", va="bottom", fontsize=12)

kw = dict(arrowstyle="-|>", mutation_scale=22, lw=2.5, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 4), **kw))
ax.plot([0, 3], [4, 4], color="black", lw=1, ls="--")
ax.plot([3, 3], [0, 4], color="black", lw=1, ls="--")
ax.plot(3, 4, "o", color="black", ms=5)
ax.text(3.15, 4.1, "$3 + j4$", ha="left", va="bottom", fontsize=15)
ax.text(1.5, -0.2, "実部 3", ha="center", va="top", fontsize=13)
ax.text(3.15, 2.0, "虚部 4", ha="left", va="center", fontsize=13)
ax.text(1.25, 2.3, "大きさ 5", ha="right", va="center", fontsize=13)
ax.add_patch(mp.Arc((0, 0), 1.6, 1.6, theta1=0, theta2=np.degrees(np.arctan2(4, 3)), lw=1.3))
ax.text(0.9, 0.42, "53°", ha="left", va="center", fontsize=13)
save(fig)
