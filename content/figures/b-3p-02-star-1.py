from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.4, 8.6)
ax.set_ylim(-0.9, 4.6)

lw = 1.6
N = (0.0, 1.8)
ys = [3.6, 1.8, 0.0]
names = ["a", "b", "c"]

# 中性点
ax.plot(*N, "o", color="black", ms=7)
ax.text(N[0] - 0.25, N[1], "中性点", ha="right", va="center", fontsize=13)

for y, n in zip(ys, names):
    # 中性点から端子までの枝
    ax.plot([N[0], 1.0], [N[1], y], color="black", lw=lw)
    ax.plot([1.0, 1.6], [y, y], color="black", lw=lw)
    ax.add_patch(mp.Rectangle((1.6, y - 0.25), 1.0, 0.5, fill=False, color="black", lw=lw))
    ax.plot([2.6, 3.2], [y, y], color="black", lw=lw)
    ax.plot(3.2, y, "o", color="black", ms=5)
    ax.text(3.2, y + 0.18, n, ha="center", va="bottom", fontsize=14)
    # 外へ出る線
    ax.plot([3.2, 8.0], [y, y], color="black", lw=lw)

ax.text(2.1, 4.05, "各相のコイル", ha="center", va="bottom", fontsize=12)

arrow = dict(arrowstyle="-|>", mutation_scale=16, lw=1.4, color="black")

# 相電圧 V_a: 中性点から端子 a へ
ax.add_patch(mp.FancyArrowPatch((0.15, 2.05), (0.95, 3.45), connectionstyle="arc3,rad=0.5", **arrow))
ax.text(-0.15, 3.15, "相電圧\n$V_a$", ha="right", va="center", fontsize=13)

# 線間電圧 V_ab: 線 b から線 a へ
ax.add_patch(mp.FancyArrowPatch((6.6, 1.85), (6.6, 3.55), **arrow))
ax.text(6.8, 2.7, "線間電圧\n$V_{ab}$", ha="left", va="center", fontsize=13)

# 線電流
ax.add_patch(mp.FancyArrowPatch((4.2, 3.6), (5.4, 3.6), **arrow))
ax.text(4.8, 3.75, "線電流", ha="center", va="bottom", fontsize=12)

save(fig)
