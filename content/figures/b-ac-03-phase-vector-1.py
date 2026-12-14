from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.2, 3.4)
th = np.pi / 3
x = np.linspace(0, 2.3 * np.pi, 500)
ax.plot(x, np.sin(x + th), color="black", lw=2)
ax.plot(x, np.sin(x), color="black", lw=2, ls="--")
ax.axhline(0, color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 2.45 * np.pi)
ax.set_ylim(-1.15, 1.8)
ax.set_xticks([])
ax.set_yticks([])
ax.text(2.45 * np.pi, -0.08, "時間 $t$", ha="right", va="top", fontsize=13)

# 山の位置
p1 = np.pi / 2 - th
p2 = np.pi / 2
for p in (p1, p2):
    ax.plot([p, p], [0, 1.3], color="black", lw=1, ls=":")
kw = dict(arrowstyle="<|-|>", mutation_scale=14, lw=1.3, color="black")
ax.add_patch(mp.FancyArrowPatch((p1, 1.22), (p2, 1.22), shrinkA=0, shrinkB=0, **kw))
ax.text((p1 + p2) / 2, 1.33, "位相差 $\\theta$", ha="center", va="bottom", fontsize=13)

ax.plot([1.25 * np.pi, 1.45 * np.pi], [1.62, 1.62], color="black", lw=2)
ax.text(1.5 * np.pi, 1.62, "先に山が来る＝進み", ha="left", va="center", fontsize=12)
ax.plot([1.25 * np.pi, 1.45 * np.pi], [1.3, 1.3], color="black", lw=2, ls="--")
ax.text(1.5 * np.pi, 1.3, "あとから来る＝遅れ", ha="left", va="center", fontsize=12)
save(fig)
