from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.2)
ax.set_aspect("equal")
ax.axis("off")
arrow = dict(arrowstyle="-|>", lw=1.4, color="black", mutation_scale=13)
th = np.linspace(0, 2 * np.pi, 300)

# 左: 直線電流と、半径 a の磁力線
cx = -2.0
ax.plot(cx + np.cos(th), np.sin(th), color="black", lw=1.2, ls="--")
ax.plot(cx, 0, "o", color="black", ms=11, mfc="white", mew=1.6)
ax.plot(cx, 0, "o", color="black", ms=3)
ax.text(cx + 0.22, 0.12, "$I_1$", fontsize=13)
ax.annotate("", xy=(cx + 0.05, 1.0), xytext=(cx - 0.05, 1.0), arrowprops=arrow)
ax.plot([cx, cx - 0.9], [0, -0.43], color="black", lw=0.9)
ax.text(cx - 0.62, -0.12, "$a$", fontsize=13)
ax.text(cx, -1.35, "$H_1 = \\frac{I_1}{2\\pi a}$", ha="center", fontsize=15)
ax.text(cx, 1.25, "磁力線一周 $2\\pi a$ で割る", ha="center", fontsize=11)

# 右: 円電流と中心 O
cx2 = 2.0
ax.plot(cx2 + np.cos(th), np.sin(th), color="black", lw=2.6)
ax.annotate("", xy=(cx2 - 0.05, 1.0), xytext=(cx2 + 0.05, 1.0), arrowprops=arrow)
ax.text(cx2 + 0.55, 0.95, "$I_2$", fontsize=13)
ax.plot(cx2, 0, "o", color="black", ms=6)
ax.text(cx2 - 0.12, -0.05, "O", ha="right", va="top", fontsize=13)
ax.plot([cx2, cx2 + 1.0], [0, 0], color="black", lw=0.9)
ax.text(cx2 + 0.5, 0.08, "$a$", ha="center", fontsize=13)
ax.text(cx2, -1.35, "$H_2 = \\frac{I_2}{2a}$", ha="center", fontsize=15)
ax.text(cx2, 1.25, "電流が全周から中心に効く", ha="center", fontsize=11)

ax.set_xlim(-3.4, 3.4)
ax.set_ylim(-1.7, 1.5)
save(fig)
