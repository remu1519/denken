from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
v = np.linspace(1, 10, 50)
ax.plot(v, 3 + 0 * v, color="black", ls="--", lw=1.4)
ax.plot(v, 2.6 + 0.1 * (v - 1), color="black", lw=2.4)
ax.text(10.2, 2.8, "理想", fontsize=12, va="center")
ax.text(10.2, 3.6, "実際", fontsize=12, va="center")
ax.annotate("傾き $\\frac{\\Delta I_C}{\\Delta V_{CE}} = h_{oe}$", xy=(8, 3.3), xytext=(3.0, 1.2),
            fontsize=13, arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(0, 12.5)
ax.set_ylim(0, 4.5)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("$V_{CE}$")
ax.set_ylabel("$I_C$")
save(fig)
