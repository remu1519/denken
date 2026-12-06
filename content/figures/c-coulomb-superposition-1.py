from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
x = np.linspace(0.45, 2.55, 400)
fa = 1 / x**2
fb = 1 / (3 - x) ** 2
ax.plot(x, fa, color="black", lw=1.2, ls="--")
ax.plot(x, -fb, color="black", lw=1.2, ls=":")
ax.plot(x, fa - fb, color="black", lw=2.4)
ax.axhline(0, color="black", lw=0.8)
ax.plot(1.5, 0, "o", color="black", ms=6)
ax.text(1.5, -1.75, "中点で 0", ha="center", fontsize=12)
ax.annotate("", xy=(1.5, -0.12), xytext=(1.5, -1.35),
            arrowprops=dict(arrowstyle="-|>", lw=1.0, color="black"))
ax.text(0.62, 3.6, "A の押し", fontsize=12)
ax.text(1.95, -3.3, "B の押し", fontsize=12)
ax.text(2.95, 3.4, "太線が合力", ha="right", fontsize=13)
ax.set_xticks([0, 1, 1.5, 3])
ax.set_xticklabels(["A", "1", "1.5", "B"])
ax.set_xlim(0, 3)
ax.set_ylim(-4.2, 4.2)
ax.set_yticks([])
ax.set_xlabel("A からの距離 [m]")
ax.set_ylabel("B 向きの力")
save(fig)
