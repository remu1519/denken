from figlib import plot, save
import numpy as np

fig, ax = plot(4.6, 4.6)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(np.cos(th), np.sin(th), color="black", lw=1.3, ls="--")
ax.plot(0, 0, "o", color="black", ms=4)
ax.text(0.08, -0.12, "中心", fontsize=12, va="top")
for a in [np.pi / 2, np.pi, 3 * np.pi / 2, 0]:
    p = np.array([np.cos(a), np.sin(a)])
    t = np.array([np.sin(a), -np.cos(a)])
    ax.plot(*p, "o", color="black", ms=8)
    ax.annotate("", xy=p + 0.7 * t, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4))
    ax.annotate("", xy=p - 0.55 * p, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color="black", lw=2.8))
ax.text(0.75, 1.15, "$v$", fontsize=15)
ax.text(-0.25, 0.62, "$F$", fontsize=15)
ax.text(-1.75, -1.75, "$F$ はいつも $v$ に直角で中心向き", fontsize=12)
ax.set_xlim(-1.9, 1.9)
ax.set_ylim(-1.95, 1.9)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
