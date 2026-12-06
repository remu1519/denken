from figlib import plot, save
import numpy as np

fig, ax = plot(4.6, 4.6)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 400)
for r, ls in [(1, "-"), (2, "--")]:
    ax.plot(r * np.cos(th), r * np.sin(th), color="black", lw=1.2, ls=ls)
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    ax.annotate("", xy=(2.5 * np.cos(a), 2.5 * np.sin(a)), xytext=(0.18 * np.cos(a), 0.18 * np.sin(a)),
                arrowprops=dict(arrowstyle="-|>", lw=1.0, color="black", mutation_scale=10))
ax.plot(0, 0, "o", color="black", ms=10)
ax.text(0.32, -0.32, "$m$", fontsize=15, ha="center", va="center",
        bbox=dict(fc="white", ec="none", pad=1))
ax.text(0.72, 0.38, "$r$", fontsize=13, ha="center", va="center",
        bbox=dict(fc="white", ec="none", pad=1))
ax.text(1.55, 1.15, "$2r$", fontsize=13, ha="center", va="center",
        bbox=dict(fc="white", ec="none", pad=1))
ax.text(0, -2.85, "本数は同じ、球の表面積は $4\\pi r^2$", ha="center", fontsize=13)
ax.set_xlim(-2.8, 2.8)
ax.set_ylim(-3.1, 2.8)
save(fig)
