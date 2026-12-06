from figlib import plot, save
import numpy as np

fig, ax = plot(4.6, 3.6)
ax.set_aspect("equal")
ax.axis("off")
t = np.linspace(-1.7, 1.7, 200)
ax.plot(t, 0.6 * t, color="black", lw=1.2, ls="--")
ax.plot(t, -0.6 * t, color="black", lw=1.2, ls="--")
for d in [(1, 0.6), (1, -0.6)]:
    v = np.array(d) / np.hypot(*d) * 1.3
    ax.annotate("", xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", lw=2.2, color="black", mutation_scale=16))
ax.plot(0, 0, "o", color="black", ms=8)
ax.text(1.85, 1.0, "向き 1", fontsize=13, va="center")
ax.text(1.85, -1.0, "向き 2", fontsize=13, va="center")
ax.text(-0.45, 0, "P", fontsize=15, ha="center", va="center")
ax.text(0.2, -1.8, "1点に電界の向きが2つ → ありえない", ha="center", fontsize=13)
ax.set_xlim(-2.0, 3.0)
ax.set_ylim(-2.0, 1.6)
save(fig)
