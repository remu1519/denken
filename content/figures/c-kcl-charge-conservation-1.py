from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot()
ax.set_xlim(-3, 3)
ax.set_ylim(-2.2, 2)
ax.set_aspect("equal")
ax.axis("off")
ax.add_patch(mp.Circle((0, 0), 0.15, color="black"))
kw = dict(arrowstyle="-|>", mutation_scale=25, lw=3, color="black")
ax.add_patch(mp.FancyArrowPatch((-2.6, 0), (-0.25, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((0.2, -0.1), (2.4, -1.4), **kw))
ax.add_patch(mp.FancyArrowPatch((0.2, 0.1), (2.4, 1.4), **kw))
ax.text(-1.5, 0.3, "入る 5 C/s", ha="center", fontsize=16)
ax.text(2.5, 1.5, "出る 4 C/s", ha="left", va="center", fontsize=16)
ax.text(2.5, -1.5, "出る 1 C/s", ha="left", va="center", fontsize=16)
ax.text(-0.6, -0.5, "分岐点には\nためられない", ha="center", va="top", fontsize=14)
ax.set_xlim(-3, 4.5)
save(fig)
