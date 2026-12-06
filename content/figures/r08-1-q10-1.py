from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
t = np.linspace(0, 4, 300)
ax.plot(t, 1 - np.exp(-t), color="black", lw=2, label="$v_R / E$")
ax.plot(t, np.exp(-t), color="black", lw=1.6, ls="--", label="$v_L / E$")
for x, yr, yl in [(1, 0.632, 0.368), (2, 0.865, 0.135)]:
    ax.plot([x, x], [0, 1], color="black", lw=0.7, ls=":")
    ax.plot(x, yr, "o", color="black", ms=5)
    ax.plot(x, yl, "o", color="black", ms=5, mfc="white")
    ax.text(x + 0.08, yr - 0.09, f"{yr}", fontsize=12)
    ax.text(x + 0.08, yl + 0.03, f"{yl}", fontsize=12)
ax.set_xlim(0, 4)
ax.set_ylim(0, 1.08)
ax.set_xticks([0, 1, 2, 3, 4])
ax.set_xticklabels(["0", "$\\tau$", "$2\\tau$", "$3\\tau$", "$4\\tau$"])
ax.set_yticks([0, 1])
ax.set_xlabel("時間 $t$")
ax.legend(loc="center right", frameon=False, fontsize=13)
save(fig)
