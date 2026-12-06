from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
r = np.linspace(1.6, 12, 300)
U = 9.0e9 * (1.6e-19) ** 2 / (r * 1e-15) / 1e-14
ax.plot(r, U, color="black", lw=1.6)
ax.plot([4], [5.76], "o", color="black", ms=6)
ax.plot([4, 4], [0, 5.76], ls=":", color="black", lw=1.2)
ax.plot([0, 4], [5.76, 5.76], ls=":", color="black", lw=1.2)
ax.text(4.4, 6.3, "$U = k\\frac{e^2}{r} \\fallingdotseq 5.8 \\times 10^{-14}$ J", fontsize=13)
ax.annotate("", xy=(5.0, 2.2), xytext=(9.5, 2.2),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(7.2, 1.0, "近づける", ha="center", fontsize=12)
ax.set_xlim(0, 12.5)
ax.set_ylim(0, 13)
ax.set_xticks([4])
ax.set_xticklabels(["4.0"])
ax.set_yticks([5.76])
ax.set_yticklabels(["5.8"])
ax.set_xlabel("重陽子間の距離 $r$ [$10^{-15}$ m]")
ax.set_ylabel("位置エネルギー [$10^{-14}$ J]")
save(fig)
