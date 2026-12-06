from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
r = np.linspace(0.45, 4, 300)
ax.plot(r, 1 / r**2, color="black", lw=1.6)
rr = np.linspace(1, 2, 100)
ax.fill_between(rr, 0, 1 / rr**2, color="0.75", lw=0)
ax.text(1.5, 0.12, "$V_{AB}$", ha="center", fontsize=14)
ax.text(1.3, 1.25, "$E = \\frac{kQ}{r^2}$", fontsize=14)
ax.set_xlim(0, 4.2)
ax.set_ylim(0, 2.2)
ax.set_xticks([1, 2])
ax.set_xticklabels(["$r_A$", "$r_B$"])
ax.set_yticks([])
ax.set_xlabel("点電荷からの距離 $r$")
ax.set_ylabel("電界の強さ $E$")
save(fig)
