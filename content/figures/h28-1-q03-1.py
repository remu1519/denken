from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
ax.set_aspect("equal")
ax.axis("off")
arrow = dict(arrowstyle="-|>", lw=1.4, color="black", mutation_scale=13)
# 直線部分
ax.plot([-3, -1], [0, 0], color="black", lw=1.8)
ax.plot([1, 3], [0, 0], color="black", lw=1.8)
ax.plot([-1, 1], [0, 0], color="black", lw=0.8, ls="--")
# 半円
th = np.linspace(np.pi, 0, 200)
ax.plot(np.cos(th), np.sin(th), color="black", lw=3)
ax.plot(0, 0, "o", color="black", ms=7)
ax.text(0, -0.25, "P", ha="center", va="top", fontsize=14)
# 直線部分の dl
ax.annotate("", xy=(2.6, 0.0), xytext=(2.0, 0.0), arrowprops=arrow)
ax.text(2.3, 0.15, "$dl$", ha="center", fontsize=13)
ax.text(-2.0, -0.45, "$dl$ と $r$ が平行で 0", ha="center", fontsize=12)
ax.text(2.0, -0.45, "$dl$ と $r$ が平行で 0", ha="center", fontsize=12)
# 半円上の dl と r
a = np.pi * 0.3
x, y = np.cos(a), np.sin(a)
ax.annotate("", xy=(0.08 * x, 0.08 * y), xytext=(x, y),
            arrowprops=dict(arrowstyle="-|>", lw=1.0, color="black", mutation_scale=11))
ax.text(0.5 * x - 0.25, 0.5 * y + 0.05, "$r$", fontsize=13)
tx, ty = np.sin(a), -np.cos(a)
ax.annotate("", xy=(1.18 * x + 0.3 * tx, 1.18 * y + 0.3 * ty),
            xytext=(1.18 * x - 0.3 * tx, 1.18 * y - 0.3 * ty),
            arrowprops=dict(arrowstyle="-|>", lw=1.4, color="black", mutation_scale=13))
ax.text(1.18 * x + 0.3 * tx + 0.1, 1.18 * y + 0.3 * ty, "$dl$", fontsize=13, va="center")
ax.text(-1.25, 1.05,"$dl \\perp r$", ha="left", fontsize=13)
ax.set_xlim(-3.1, 3.1)
ax.set_ylim(-0.7, 1.4)
save(fig)
