from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.8, 5.0)
w = 2.0
H = 4.8
layers = [  # (厚さ比, 塗り, 誘電率, 換算厚さ, 電界)
    (1 / 6, "0.93", r"$2\varepsilon_0$", r"$\dfrac{d}{12}$", r"$\dfrac{9V}{5d}$"),
    (1 / 3, "0.82", r"$3\varepsilon_0$", r"$\dfrac{d}{9}$", r"$\dfrac{6V}{5d}$"),
    (1 / 2, "0.62", r"$6\varepsilon_0$", r"$\dfrac{d}{12}$", r"$\dfrac{3V}{5d}$"),
]
y = H
xs1, xs2 = w + 0.9, w + 2.5
ax.text(xs1, H + 0.35, "換算厚さ", ha="center", fontsize=12)
ax.text(xs2, H + 0.35, "電界", ha="center", fontsize=12)
for t, fc, eps, gap, e in layers:
    h = t * H
    y -= h
    ax.add_patch(Rectangle((0, y), w, h, facecolor=fc, edgecolor="black", lw=0.8))
    yc = y + h / 2
    ax.text(w / 2, yc, eps, ha="center", va="center", fontsize=14)
    ax.text(xs1, yc, gap, ha="center", va="center", fontsize=16)
    ax.text(xs2, yc, e, ha="center", va="center", fontsize=16)
for yy in (H, 0):
    ax.plot([0, w], [yy, yy], color="black", lw=3)
ax.text(w / 2, H + 0.35, "コンデンサA", ha="center", fontsize=12)
ax.text(xs1, -0.55, r"合計 $\dfrac{5d}{18}$", ha="center", va="center", fontsize=13)
ax.set_xlim(-0.2, xs2 + 0.6)
ax.set_ylim(-1.1, H + 0.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
