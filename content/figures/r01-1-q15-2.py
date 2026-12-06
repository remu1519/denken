from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
x = np.linspace(0.45, 4, 300)
ax.plot(x, 1 / x**2, color="black", lw=1.6)
xx = np.linspace(1, 2.5, 100)
ax.fill_between(xx, 0, 1 / xx**2, color="0.75", lw=0)
ax.text(1.6, 0.12, "$W$", ha="center", fontsize=15)
ax.text(1.15, 1.3, "$F = \\dfrac{Q^2}{16\\pi\\varepsilon_0 x^2}$", fontsize=17)
ax.set_xlim(0, 4.2)
ax.set_ylim(0, 2.2)
ax.set_xticks([1, 2.5])
ax.set_xticklabels(["$h$", "$z$"])
ax.set_yticks([])
ax.set_xlabel("床からの高さ $x$")
ax.set_ylabel("吸引力 $F$")
save(fig)
