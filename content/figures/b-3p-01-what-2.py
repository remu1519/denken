from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.8, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 11.4)
ax.set_ylim(-0.9, 4.7)

kw = dict(arrowstyle="-|>", mutation_scale=16, lw=1.6, color="black")

# 左側: 3組を別々に送ると6本
ax.text(2.2, 4.4, "別々に送ると6本", ha="center", fontsize=13)
for i, y in enumerate([3.5, 2.1, 0.7]):
    ax.add_patch(mp.Circle((0, y - 0.3), 0.3, fill=False, color="black", lw=1.6))
    ax.text(0, y - 0.3, "abc"[i], ha="center", va="center", fontsize=13)
    ax.plot([0, 4.0], [y, y], color="black", lw=1.6)
    ax.plot([0, 4.0], [y - 0.6, y - 0.6], color="black", lw=1.6)
    ax.add_patch(mp.Rectangle((4.0, y - 0.75), 0.5, 0.9, fill=False, color="black", lw=1.6))
    ax.add_patch(mp.FancyArrowPatch((1.6, y), (2.6, y), **kw))
    ax.add_patch(mp.FancyArrowPatch((2.6, y - 0.6), (1.6, y - 0.6), **kw))

# 右側: 帰りを1本にまとめる
ox = 6.6
ax.text(ox + 2.2, 4.4, "帰りを1本にまとめる", ha="center", fontsize=13)
ys = [3.5, 2.5, 1.5]
for i, y in enumerate(ys):
    ax.add_patch(mp.Circle((ox, y), 0.35, fill=False, color="black", lw=1.6))
    ax.text(ox, y, "abc"[i], ha="center", va="center", fontsize=13)
    ax.plot([ox + 0.35, ox + 4.0], [y, y], color="black", lw=1.6)
    ax.add_patch(mp.Rectangle((ox + 4.0, y - 0.3), 0.5, 0.6, fill=False, color="black", lw=1.6))
    ax.add_patch(mp.FancyArrowPatch((ox + 1.6, y), (ox + 2.6, y), **kw))
    ax.plot([ox - 0.6, ox - 0.35], [y, y], color="black", lw=1.6)
    ax.plot([ox + 4.5, ox + 4.8], [y, y], color="black", lw=1.6)
ax.plot([ox - 0.6, ox - 0.6], [3.5, 0.4], color="black", lw=1.6)
ax.plot([ox + 4.8, ox + 4.8], [3.5, 0.4], color="black", lw=1.6)
ax.plot([ox - 0.6, ox + 4.8], [0.4, 0.4], color="black", lw=1.6, ls="--")
ax.text(ox + 2.1, 0.15, "3つの電流の和が流れる", ha="center", va="top", fontsize=12)
save(fig)
