from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.8, 3.4)
w, h = 2.2, 1.6

# 左: 上下に重ねる -> 直列
x0 = 0.0
ax.add_patch(Rectangle((x0, 0), w, h / 2, facecolor="0.75", edgecolor="none"))
for y in (h, 0):
    ax.plot([x0, x0 + w], [y, y], color="black", lw=3)
ax.plot([x0, x0 + w], [h / 2, h / 2], color="black", lw=1, ls=":")
ax.text(x0 + w / 2, h + 0.35, "上下に重ねる", ha="center", fontsize=13)
ax.text(x0 + w / 2, -0.5, "直列", ha="center", va="center", fontsize=15)
ax.text(x0 + w / 2, -1.05, "$Q$ が共通", ha="center", va="center", fontsize=13)

# 右: 左右に並べる -> 並列
x1 = 3.2
ax.add_patch(Rectangle((x1 + w / 2, 0), w / 2, h, facecolor="0.75", edgecolor="none"))
for y in (h, 0):
    ax.plot([x1, x1 + w], [y, y], color="black", lw=3)
ax.plot([x1 + w / 2, x1 + w / 2], [0, h], color="black", lw=1, ls=":")
ax.text(x1 + w / 2, h + 0.35, "左右に並べる", ha="center", fontsize=13)
ax.text(x1 + w / 2, -0.5, "並列", ha="center", va="center", fontsize=15)
ax.text(x1 + w / 2, -1.05, "$V$ が共通", ha="center", va="center", fontsize=13)

ax.set_xlim(-0.2, x1 + w + 0.2)
ax.set_ylim(-1.4, h + 0.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
