from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.0, 3.4)
t = np.linspace(0, 2.15, 400)
ax.plot(t, np.sin(2 * np.pi * t), color="black", lw=2)
ax.axhline(0, color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 2.3)
ax.set_ylim(-1.75, 1.6)
ax.set_xticks([])
ax.set_yticks([1, 0, -1])
ax.set_yticklabels(["$V_m$", "0", "$-V_m$"], fontsize=15)
ax.text(2.3, -0.08, "時間 $t$", ha="right", va="top", fontsize=13)
ax.text(-0.04, 1.6, "電圧 $v$", ha="right", va="top", fontsize=13)

# 最大値
ax.plot([0, 0.25], [1, 1], color="black", lw=1, ls="--")
ax.text(0.27, 1.06, "最大値", ha="left", va="bottom", fontsize=13)

# 周期
kw = dict(arrowstyle="<|-|>", mutation_scale=16, lw=1.4, color="black")
ax.plot([1.75, 1.75], [-1, -1.3], color="black", lw=1, ls="--")
ax.plot([0.75, 0.75], [-1, -1.3], color="black", lw=1, ls="--")
ax.add_patch(mp.FancyArrowPatch((0.75, -1.22), (1.75, -1.22), **kw))
ax.text(1.25, -1.28, "周期 $T$", ha="center", va="top", fontsize=13)

ax.text(0.25, 0.45, "＋向き", ha="center", va="center", fontsize=12)
ax.text(0.75, -0.45, "−向き", ha="center", va="center", fontsize=12)
save(fig)
