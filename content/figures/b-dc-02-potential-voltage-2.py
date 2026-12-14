from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.5, 10.5)
ax.set_ylim(-1.0, 7.4)

kw = dict(arrowstyle="-|>", mutation_scale=22, lw=2.2, color="black")
# ポンプ（電池）
ax.add_patch(mp.Rectangle((0.3, 1.5), 2.0, 3.0, fill=False, color="black", lw=2))
ax.text(1.3, 3.0, "電池は\nポンプ", ha="center", va="center", fontsize=13)
# 上の水路
ax.plot([1.3, 1.3], [4.5, 6.0], color="black", lw=2)
ax.plot([1.3, 6.0], [6.0, 6.0], color="black", lw=2)
ax.add_patch(mp.FancyArrowPatch((2.5, 6.4), (5.0, 6.4), **kw))
ax.text(3.75, 6.6, "高い所", ha="center", va="bottom", fontsize=13)
# 坂（抵抗）
ax.plot([6.0, 9.0], [6.0, 0.0], color="black", lw=2)
ax.add_patch(mp.FancyArrowPatch((7.1, 4.6), (8.5, 1.8), **kw))
ax.text(8.4, 3.9, "抵抗は\n下り坂", ha="left", va="center", fontsize=13)
# 下の水路
ax.plot([9.0, 1.3], [0.0, 0.0], color="black", lw=2)
ax.plot([1.3, 1.3], [0.0, 1.5], color="black", lw=2)
ax.add_patch(mp.FancyArrowPatch((6.5, -0.4), (3.5, -0.4), **kw))
ax.text(5.0, -0.6, "低い所", ha="center", va="top", fontsize=13)
# ポンプ内の持ち上げ
ax.add_patch(mp.FancyArrowPatch((-0.2, 1.8), (-0.2, 4.2), **kw))
save(fig)
