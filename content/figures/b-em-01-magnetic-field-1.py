from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.0, 4.4)
ax.set_aspect("equal")
ax.axis("off")

a = 1.0  # 磁極の位置 N(-a,0) S(+a,0)
x = np.linspace(-4.2, 4.2, 800)
y = np.linspace(-3.0, 3.0, 600)
X, Y = np.meshgrid(x, y)
r1 = np.hypot(X + a, Y)
r2 = np.hypot(X - a, Y)
psi = (X + a) / r1 - (X - a) / r2
# 磁石の中は描かない
inside = (np.abs(X) < 1.35) & (np.abs(Y) < 0.42)
psi = np.ma.masked_where(inside, psi)

levels = [0.8, 1.15, 1.5]
ax.contour(X, Y, psi, levels=levels, colors="black", linewidths=1.2)

# 矢印: 各磁力線の真上と真下で右向き
for lv in levels:
    for sgn in (1, -1):
        mask = sgn * y > 0.5
        ys = y[mask]
        cs = psi[mask, 400]
        y0 = ys[np.argmin(np.abs(cs - lv))]
        ax.annotate("", xy=(0.12, y0), xytext=(-0.12, y0),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))

# 棒磁石
ax.add_patch(mp.Rectangle((-1.35, -0.42), 1.35, 0.84, fc="white", ec="black", lw=1.8, zorder=3))
ax.add_patch(mp.Rectangle((0, -0.42), 1.35, 0.84, fc="white", ec="black", lw=1.8, zorder=3))
ax.text(-0.67, 0, "N", ha="center", va="center", fontsize=18, zorder=4)
ax.text(0.67, 0, "S", ha="center", va="center", fontsize=18, zorder=4)

ax.text(-2.6, -0.1, "N極から出る", ha="center", va="center", fontsize=13)
ax.text(2.6, -0.1, "S極へ入る", ha="center", va="center", fontsize=13)
ax.text(0, -2.75, "線が混んでいる極の近くほど磁界が強い", ha="center", fontsize=13)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-3.0, 2.5)
save(fig)
