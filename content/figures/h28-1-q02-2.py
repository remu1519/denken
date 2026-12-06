from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
x = np.linspace(0, 1, 100)
ax.plot(x, 1 - x, color="black", lw=1.8)
ax.plot(x, np.full_like(x, 0.5), color="black", lw=1.2, ls="--")
ax.text(0.12, 0.92, "電位 $V(x)$: 直線で下がる", fontsize=13)
ax.text(0.58, 0.56, "電界 $E = V/d$: 一定", fontsize=13)
ax.set_xlim(0, 1.05)
ax.set_ylim(0, 1.15)
ax.set_xticks([0, 1])
ax.set_xticklabels(["A", "B"])
ax.set_yticks([0, 1])
ax.set_yticklabels(["0", "$V$"])
ax.set_xlabel("極板 A からの距離 $x$")
save(fig)
