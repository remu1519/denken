from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
t = [0, 10, 10, 20, 20, 30, 30, 40]
v = [8, 8, 0, 0, 8, 8, 0, 0]
ax.fill_between([0, 10], 0, 8, color="black", alpha=0.18, lw=0)
ax.fill_between([20, 30], 0, 8, color="black", alpha=0.18, lw=0)
ax.plot(t, v, color="black", lw=2)
ax.plot([0, 40], [4, 4], color="black", lw=1.4, ls="--")
ax.text(40.5, 4, "平均 4 V", va="center", fontsize=12)
ax.text(5, 8.5, "8 V", ha="center", fontsize=12)
ax.text(15, 1.0, "0 V", ha="center", fontsize=12)
ax.set_xlim(0, 40)
ax.set_ylim(0, 10)
ax.set_xticks([0, 10, 20, 30, 40])
ax.set_yticks([0, 4, 8])
ax.set_xlabel("$t$ [ms]")
ax.set_ylabel("$v$ [V]")
save(fig)
