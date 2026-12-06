from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 2.8)
ax.add_patch(mp.Circle((0.8, 0), 0.5, fill=False, lw=1.6, color="black"))
ax.add_patch(mp.Circle((3.6, 0), 1.0, fill=False, lw=1.6, color="black"))
ax.plot([1.3, 2.6], [0, 0], color="black", lw=2.4)
ax.text(0.8, 0, "$a$", ha="center", va="center", fontsize=14)
ax.text(3.6, 0, "$2a$", ha="center", va="center", fontsize=14)
ax.text(0.8, -0.85, r"$\frac{1}{3}Q$", ha="center", fontsize=15)
ax.text(3.6, -1.4, r"$\frac{2}{3}Q$", ha="center", fontsize=15)
ax.text(1.95, 0.2, "同じ電位", ha="center", fontsize=12)
ax.set_xlim(0, 4.8)
ax.set_ylim(-1.8, 1.2)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
