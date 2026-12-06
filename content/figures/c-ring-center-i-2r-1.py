from figlib import plot, save
import numpy as np

fig, ax = plot(4.4, 4.4)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(th), np.sin(th), color="black", lw=1.2)
for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    x, y = np.cos(a), np.sin(a)
    ax.plot([0.12 * x, x], [0.12 * y, y], color="black", lw=0.8, ls=":")
    tx, ty = -np.sin(a), np.cos(a)
    ax.annotate("", xy=(1.15 * x + 0.3 * tx, 1.15 * y + 0.3 * ty),
                xytext=(1.15 * x - 0.3 * tx, 1.15 * y - 0.3 * ty),
                arrowprops=dict(arrowstyle="-|>", lw=1.4, color="black", mutation_scale=12))
ax.plot(0, 0, "o", color="black", ms=11, mfc="white")
ax.plot(0, 0, "o", color="black", ms=3)
ax.text(1.4, 0.0, "$dl$", fontsize=13, va="center")
ax.text(0.45, -0.18, "$r$", fontsize=13)
ax.text(0, -1.65, "どの $dl$ も $r$ と直角、磁界は全部同じ向き", ha="center", fontsize=12)
ax.set_xlim(-1.75, 1.75)
ax.set_ylim(-1.85, 1.6)
save(fig)
