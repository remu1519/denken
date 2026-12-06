from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
beta = 0.1
A = np.logspace(0, 4, 400)
Af = A / (1 + A * beta)
ax.semilogx(A, Af, color="black", lw=2)
ax.plot([A[0], A[-1]], [1 / beta, 1 / beta], color="black", lw=0.9, ls="--")
ax.text(1.3, 10.4, "$1/\\beta = 10$", fontsize=13)
ax.set_xlim(A[0], A[-1])
ax.set_ylim(0, 12)
ax.set_xticks([1, 10, 100, 1000, 10000])
ax.set_xticklabels(["1", "10", "100", "1000", "10000"])
ax.set_yticks([0, 5, 10])
ax.set_xlabel("増幅回路そのものの増幅度 $A_v$")
ax.set_ylabel("全体の増幅度")
ax.text(150, 6.0, "$\\beta = 0.1$ のとき", fontsize=12)
save(fig)
