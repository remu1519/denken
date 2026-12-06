from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
a = 1.0
r_in = np.linspace(0, a, 50)
r_out = np.linspace(a, 5, 300)
ax.plot(r_in, np.ones_like(r_in), color="black", lw=1.6)
ax.plot(r_out, a / r_out, color="black", lw=1.6)
ax.axvline(a, color="black", ls=":", lw=1.0)
ax.text(0.5, 1.07, "導体の中", ha="center", fontsize=12)
ax.text(2.0, 0.62, "$V = \\dfrac{Q}{4\\pi\\varepsilon_0 r}$", fontsize=15)
ax.set_xlim(0, 5.2)
ax.set_ylim(0, 1.3)
ax.set_xticks([a])
ax.set_xticklabels(["$a$"])
ax.set_yticks([1])
ax.set_yticklabels(["$\\dfrac{Q}{4\\pi\\varepsilon_0 a}$"])
ax.set_xlabel("球の中心からの距離 $r$")
ax.set_ylabel("電位 $V$")
save(fig)
