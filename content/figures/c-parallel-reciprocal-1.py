from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.8)
v = np.linspace(0, 10, 10)
g1, g2 = 0.3, 0.5
ax.plot(v, g1 * v, color="black", lw=1.2, ls="--")
ax.plot(v, g2 * v, color="black", lw=1.2, ls=":")
ax.plot(v, (g1 + g2) * v, color="black", lw=2.4)
ax.text(10.2, g1 * 10, "$R_1$ だけ", va="center")
ax.text(10.2, g2 * 10, "$R_2$ だけ", va="center")
ax.text(10.2, (g1 + g2) * 10, "並列", va="center")
ax.annotate("", xy=(5, (g1 + g2) * 5), xytext=(5, g2 * 5),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.annotate("$V/R_1$ ぶん上乗せ", xy=(5.1, 3.3), xytext=(0.5, 6.8), fontsize=12,
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
ax.set_xlim(0, 13)
ax.set_ylim(0, 9)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("電圧 $V$")
ax.set_ylabel("電流 $I$")
save(fig)
