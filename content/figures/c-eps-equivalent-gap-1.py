from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.4, 3.8)
w = 2.2

# 左: 実物 2 mm (εr=2) + 4 mm (εr=4)
x0 = 0.0
ax.add_patch(Rectangle((x0, 4), w, 2, facecolor="0.88", edgecolor="none"))
ax.add_patch(Rectangle((x0, 0), w, 4, facecolor="0.65", edgecolor="none"))
for y in (6, 0):
    ax.plot([x0 - 0.1, x0 + w + 0.1], [y, y], color="black", lw=3)
ax.text(x0 + w / 2, 5, "$\\varepsilon_r$ = 2\n2 mm", ha="center", va="center", fontsize=12)
ax.text(x0 + w / 2, 2, "$\\varepsilon_r$ = 4\n4 mm", ha="center", va="center", fontsize=12)
ax.text(x0 + w / 2, 6.6, "実物 6 mm", ha="center", fontsize=13)

ax.annotate("", xy=(3.4, 3), xytext=(2.6, 3),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6, mutation_scale=14))
ax.text(3.0, 3.6, "$d \\div \\varepsilon_r$", ha="center", fontsize=13)

# 右: 真空 1 mm + 1 mm
x1 = 3.8
ax.plot([x1 - 0.1, x1 + w + 0.1], [4, 4], color="black", lw=3)
ax.plot([x1 - 0.1, x1 + w + 0.1], [2, 2], color="black", lw=3)
ax.plot([x1, x1 + w], [3, 3], color="black", lw=1, ls=":")
ax.text(x1 + w + 0.25, 3.5, "1 mm", va="center", fontsize=12)
ax.text(x1 + w + 0.25, 2.5, "1 mm", va="center", fontsize=12)
ax.text(x1 + w / 2, 4.6, "真空 2 mm", ha="center", fontsize=13)

ax.set_xlim(-0.4, 7.2)
ax.set_ylim(-0.5, 7.3)
ax.axis("off")
save(fig)
