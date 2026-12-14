from figlib import plot, save
import numpy as np

fig, ax = plot(5.4, 3.6)
r = np.linspace(0.45, 4.0, 400)
ax.plot(r, 1 / r, color="black", lw=2.0)
ax.plot(r, 1 / r**2, color="black", lw=1.6, ls="--")
ax.set_xlim(0, 4.2)
ax.set_ylim(0, 2.6)
ax.set_xticks([1, 2, 3, 4])
ax.set_xticklabels(["$r$", "$2r$", "$3r$", "$4r$"], fontsize=14)
ax.set_yticks([0.25, 0.5, 1])
ax.set_yticklabels(["1/4", "1/2", "1"], fontsize=13)
for x, y in ((2, 0.5), (2, 0.25)):
    ax.plot([x, x], [0, y], color="black", lw=0.8, ls=":")
    ax.plot([0, x], [y, y], color="black", lw=0.8, ls=":")
ax.plot([1, 2, 2], [1, 0.5, 0.25], "o", color="black", ms=5)
ax.text(2.9, 0.48, "電位  $1/r$", fontsize=14, ha="left", va="bottom")
ax.text(0.78, 2.15, "電界  $1/r^2$", fontsize=14, ha="left", va="center")
ax.set_xlabel("電荷からの距離", fontsize=13)
save(fig)
