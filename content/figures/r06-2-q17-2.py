from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.2)
k = np.linspace(1, 4, 200)          # x / d
V = 1000 * 11 / (1 + 10 / k)
vb = 1000 * 33 / 13
ax.plot(k, V, color="black", lw=2)
ax.plot([3, 3], [800, vb], color="black", lw=0.8, ls=":")
ax.plot([1, 3], [vb, vb], color="black", lw=0.8, ls=":")
ax.plot([3], [vb], "o", color="black")
ax.text(3.1, vb - 250, "ここで放電\n2538 V", fontsize=13)
ax.text(1.3, 880, "最初は 1000 V", fontsize=13)
ax.set_xlim(1, 4)
ax.set_ylim(800, 3200)
ax.set_xticks([1, 2, 3, 4])
ax.set_xticklabels(["$d$", "$2d$", "$3d$", "$4d$"])
ax.set_xlabel("右側の間隔 $x$")
ax.set_ylabel("電極の電圧 [V]")
save(fig)
