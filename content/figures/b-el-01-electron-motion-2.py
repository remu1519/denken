from figlib import plot, save
import numpy as np

fig, ax = plot(4.8, 4.8)
# 磁界は紙面の奥向き
for x in np.arange(-1.6, 1.7, 0.8):
    for y in np.arange(-1.6, 1.7, 0.8):
        if x * x + y * y < 0.2 or (abs(x) < 0.1 and y < -0.5 and y > -1.2):
            continue
        ax.text(x, y, "×", ha="center", va="center", fontsize=11)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(np.cos(th), np.sin(th), color="black", lw=1.3, ls="--")
ax.plot(0, 0, "o", color="black", ms=4)
p = np.array([0.0, -1.0])
ax.plot(*p, "o", color="black", ms=9)
ax.annotate("", xy=p + np.array([-0.85, 0]), xytext=p,
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.annotate("", xy=p + np.array([0, 0.6]), xytext=p,
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.8))
ax.text(-1.0, -1.3, "$v$", fontsize=15)
ax.text(-0.3, -0.6, "$F$", fontsize=15)
ax.annotate("", xy=(0.72, -0.72), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-", color="black", lw=1.0))
ax.text(0.45, -0.25, "$r$", fontsize=15)
ax.text(0, 2.05, "磁界 $B$ は紙面の奥向き ×", ha="center", fontsize=12)
ax.text(0, -2.1, "$F$ は $v$ に直角で、いつも中心を向く", ha="center", va="top", fontsize=12)
ax.set_xlim(-2.0, 2.0)
ax.set_ylim(-2.5, 2.4)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
