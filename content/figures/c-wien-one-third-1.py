from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
x = np.logspace(-1.3, 1.3, 400)
beta = x / np.sqrt((1 - x**2) ** 2 + (3 * x) ** 2)
ax.semilogx(x, beta, color="black", lw=2)
ax.plot([1, 1], [0, 1 / 3], color="black", lw=0.9, ls="--")
ax.plot([x[0], 1], [1 / 3, 1 / 3], color="black", lw=0.9, ls="--")
ax.text(1.15, 0.345, "$\\omega CR = 1$ で最大 $\\frac{1}{3}$", fontsize=13)
ax.set_xlim(x[0], x[-1])
ax.set_ylim(0, 0.42)
ax.set_yticks([0, 1 / 3])
ax.set_yticklabels(["0", "1/3"])
ax.set_xticks([0.1, 1, 10])
ax.set_xticklabels(["0.1", "1", "10"])
ax.set_xlabel("$\\omega CR$")
ax.set_ylabel("$v_+ / v_o$ の大きさ")
save(fig)
