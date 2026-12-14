from figlib import plot, save
import matplotlib.patches as mp
import numpy as np

fig, ax = plot(5.0, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 5.6)
ax.set_ylim(-1.0, 4.6)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((3, 0), (3, 4), **kw))
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 4), **kw))
ax.plot([2.75, 2.75, 3], [0, 0.25, 0.25], color="black", lw=1)
t = np.linspace(0, np.arctan2(4, 3), 30)
ax.plot(0.8 * np.cos(t), 0.8 * np.sin(t), color="black", lw=1)
ax.text(0.95, 0.4, r"$\theta$", fontsize=14, ha="left", va="center")

ax.text(1.5, -0.2, "抵抗 $R$ = 3 [Ω]", ha="center", va="top", fontsize=13)
ax.text(3.2, 2.0, "リアクタンス\n$X_L$ = 4 [Ω]", ha="left", va="center", fontsize=13)
ax.text(1.3, 2.3, "インピーダンス\n$Z$ = 5 [Ω]", ha="right", va="center", fontsize=13)
save(fig)
