from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.8, 3.8)
W, H = 4.8, 2.0
parts = [  # (面積比, 塗り, 誘電率, 容量)
    (1 / 6, "0.93", r"$2\varepsilon_0$", r"$\dfrac{1}{3}$"),
    (1 / 3, "0.82", r"$3\varepsilon_0$", r"$1$"),
    (1 / 2, "0.62", r"$6\varepsilon_0$", r"$3$"),
]
x = 0
for s, fc, eps, c in parts:
    w = s * W
    ax.add_patch(Rectangle((x, 0), w, H, facecolor=fc, edgecolor="black", lw=0.8))
    ax.text(x + w / 2, H / 2, eps, ha="center", va="center", fontsize=14)
    ax.text(x + w / 2, -0.55, c, ha="center", va="center", fontsize=16)
    x += w
for yy in (H, 0):
    ax.plot([0, W], [yy, yy], color="black", lw=3)
ax.text(W / 2, H + 0.35, r"コンデンサB  どれにも同じ $V$", ha="center", fontsize=12)
ax.text(W / 2, -1.5, r"容量 $\times \dfrac{\varepsilon_0 S}{d}$  合計 $\dfrac{13}{3}$", ha="center", va="center", fontsize=13)
ax.set_xlim(-0.2, W + 0.2)
ax.set_ylim(-1.95, H + 0.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
