from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
A = np.array([2, 3, 4, 6, 12, 16, 28, 40, 56, 90, 120, 160, 200, 238])
B = np.array([1.11, 2.57, 7.07, 5.33, 7.68, 7.98, 8.45, 8.55, 8.79, 8.70, 8.51, 8.25, 7.92, 7.57])
ax.plot(A, B, color="black", lw=1.6)
ax.plot([2, 3], [1.11, 2.57], "o", color="black", ms=5)
ax.text(8, 1.0, "$^2$H", fontsize=13)
ax.text(8, 2.5, "$^3$He", fontsize=13)
ax.plot([56], [8.79], "o", color="black", ms=5)
ax.text(56, 9.3, "Fe", ha="center", fontsize=13)
ax.annotate("", xy=(40, 5.6), xytext=(5, 4.2),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.4))
ax.text(28, 3.6, "融合で上る", fontsize=12)
ax.annotate("", xy=(120, 6.3), xytext=(225, 6.3),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.4))
ax.text(172, 5.3, "分裂で上る", ha="center", fontsize=12)
ax.set_xlim(0, 245)
ax.set_ylim(0, 10.5)
ax.set_xticks([0, 50, 100, 150, 200])
ax.set_yticks([0, 2, 4, 6, 8])
ax.set_xlabel("質量数 $A$")
ax.set_ylabel("核子1個あたりの\n結合エネルギー [MeV]")
save(fig)
