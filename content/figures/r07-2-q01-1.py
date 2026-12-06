from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.6, 3.4)
w, h = 2.0, 1.2

# 右半分: 誘電体
ax.add_patch(Rectangle((w, 0), w, h, facecolor="0.75", edgecolor="none"))
for y in (h, 0):
    ax.plot([0, 2 * w], [y, y], color="black", lw=3)
ax.plot([w, w], [0, h], color="black", lw=1, ls=":")
ax.text(w / 2, h / 2, "真空", ha="center", va="center", fontsize=13)
ax.text(1.5 * w, h / 2, "$\\varepsilon_r$ = 5", ha="center", va="center", fontsize=13)
ax.text(w / 2, -0.55, "$\\frac{1}{2}C_0$", ha="center", va="center", fontsize=17)
ax.text(1.5 * w, -0.55, "$\\frac{5}{2}C_0$", ha="center", va="center", fontsize=17)
ax.text(w, -1.35, "並列なので足す → $3C_0$", ha="center", va="center", fontsize=14)
ax.text(w, h + 0.4, "面積 $S/2$ ずつに分ける", ha="center", va="center", fontsize=13)

ax.set_xlim(-0.3, 2 * w + 0.3)
ax.set_ylim(-1.8, h + 0.8)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
