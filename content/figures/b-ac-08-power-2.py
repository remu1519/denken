from figlib import plot, save
import matplotlib.patches as mp
import numpy as np

fig, ax = plot(5.2, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.4, 5.8)
ax.set_ylim(-1.0, 4.6)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((3, 0), (3, 4), **kw))
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 4), **kw))
ax.plot([2.75, 2.75, 3], [0, 0.25, 0.25], color="black", lw=1)
t = np.linspace(0, np.arctan2(4, 3), 30)
ax.plot(0.8 * np.cos(t), 0.8 * np.sin(t), color="black", lw=1)
ax.text(0.95, 0.4, r"$\theta$", fontsize=14, ha="left", va="center")

ax.text(1.5, -0.2, "有効電力 $P = VI\\cos\\theta$ [W]", ha="center", va="top", fontsize=12.5)
ax.text(3.2, 2.0, "無効電力\n$Q = VI\\sin\\theta$\n[var]", ha="left", va="center", fontsize=12.5)
ax.text(1.3, 2.4, "皮相電力\n$S = VI$\n[V·A]", ha="right", va="center", fontsize=12.5)
save(fig)
