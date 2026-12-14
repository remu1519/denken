from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 3.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.3, 10.3)
ax.set_ylim(-2.8, 3.5)

# 導線
ax.plot([0, 10], [0.8, 0.8], color="black", lw=2)
ax.plot([0, 10], [-0.8, -0.8], color="black", lw=2)

# 電子
for x, y in [(1.0, 0.3), (2.3, -0.35), (3.6, 0.25), (6.4, -0.3), (7.7, 0.35), (9.0, -0.2)]:
    ax.add_patch(mp.Circle((x, y), 0.28, fill=False, color="black", lw=1.6))
    ax.text(x, y - 0.02, "−", ha="center", va="center", fontsize=15)

# 断面
ax.plot([5, 5], [-1.1, 1.1], color="black", lw=1.6, ls="--")
ax.text(5, 2.9, "点線の断面を1秒に通る電荷が電流", ha="center", va="bottom", fontsize=13)

kw = dict(arrowstyle="-|>", mutation_scale=22, lw=2.4, color="black")
ax.add_patch(mp.FancyArrowPatch((3.5, 1.6), (6.5, 1.6), **kw))
ax.text(5, 1.95, "電流の向き", ha="center", va="bottom", fontsize=13)
ax.add_patch(mp.FancyArrowPatch((6.5, -1.6), (3.5, -1.6), **kw))
ax.text(5, -1.95, "電子が進む向き", ha="center", va="top", fontsize=13)
save(fig)
