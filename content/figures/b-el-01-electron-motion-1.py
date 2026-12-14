from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.6, 9.6)
ax.set_ylim(-2.9, 3.6)

# 極板
ax.plot([0, 0], [-1.8, 1.8], color="black", lw=4)
ax.plot([8, 8], [-1.8, 1.8], color="black", lw=4)
ax.text(0, 2.1, "−極板", ha="center", va="bottom", fontsize=13)
ax.text(8, 2.1, "+極板", ha="center", va="bottom", fontsize=13)

# 電子の位置。等加速度なので間隔が広がる
xs = [0.5, 1.2, 2.3, 3.9, 6.0]
for x in xs:
    ax.add_patch(mp.Circle((x, 0), 0.28, fill=False, color="black", lw=1.6))
    ax.text(x, -0.02, "−", ha="center", va="center", fontsize=14)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2.2, color="black")
ax.add_patch(mp.FancyArrowPatch((2.5, 1.1), (5.5, 1.1), **kw))
ax.text(4, 1.35, "力 $eE$", ha="center", va="bottom", fontsize=14)
ax.add_patch(mp.FancyArrowPatch((5.5, -1.1), (2.5, -1.1), **kw))
ax.text(4, -1.35, "電界 $E$ の向き", ha="center", va="top", fontsize=13)
ax.text(4, -2.3, "同じ時間ごとの位置。だんだん速くなる", ha="center", va="top", fontsize=12)
save(fig)
