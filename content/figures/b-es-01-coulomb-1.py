from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 4.2)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.5, 10.5)
ax.set_ylim(-4.6, 3.2)

kw = dict(arrowstyle="-|>", mutation_scale=22, lw=2.4, color="black")


def charge(x, y, sign):
    ax.add_patch(mp.Circle((x, y), 0.55, fill=False, color="black", lw=1.8))
    ax.text(x, y - 0.03, sign, ha="center", va="center", fontsize=20)


# 上段: 同じ符号は反発
ax.text(5, 2.5, "同じ符号は押し合う", ha="center", va="bottom", fontsize=14)
charge(3.5, 1.0, "+")
charge(6.5, 1.0, "+")
ax.add_patch(mp.FancyArrowPatch((2.8, 1.0), (0.6, 1.0), **kw))
ax.add_patch(mp.FancyArrowPatch((7.2, 1.0), (9.4, 1.0), **kw))

# 下段: 違う符号は引き合う
ax.text(5, -1.5, "違う符号は引き合う", ha="center", va="bottom", fontsize=14)
charge(1.5, -3.0, "+")
charge(8.5, -3.0, "−")
ax.add_patch(mp.FancyArrowPatch((2.2, -3.0), (4.4, -3.0), **kw))
ax.add_patch(mp.FancyArrowPatch((7.8, -3.0), (5.6, -3.0), **kw))
save(fig)
