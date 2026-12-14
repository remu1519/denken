from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 2.9)
ax.axis("off")
ax.set_xlim(59.55, 60.95)
ax.set_ylim(-1.7, 2.6)

# 数直線
ax.plot([59.65, 60.85], [0, 0], color="black", lw=1.8)
for x, name in [(60.0, "真の値 T\n60.0 kg"), (60.5, "測定値 M\n60.5 kg")]:
    ax.plot([x, x], [-0.18, 0.18], color="black", lw=2.2)
    ax.text(x, -0.4, name, ha="center", va="top", fontsize=13, linespacing=1.4)

kw = dict(arrowstyle="-|>", mutation_scale=22, lw=2.2, color="black")
ax.add_patch(mp.FancyArrowPatch((60.0, 0.75), (60.5, 0.75), **kw))
ax.text(60.25, 0.95, "誤差 M − T = +0.5", ha="center", va="bottom", fontsize=13)
ax.add_patch(mp.FancyArrowPatch((60.5, 1.75), (60.0, 1.75), **kw))
ax.text(60.25, 1.95, "補正 T − M = −0.5", ha="center", va="bottom", fontsize=13)
save(fig)
