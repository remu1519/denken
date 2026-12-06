from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
f = np.logspace(0, 6, 400)
A0, fc, beta = 1000, 100, 0.01
A = A0 / np.abs(1 + 1j * f / fc)
fcf = fc * (1 + A0 * beta)
Af = A0 / (1 + A0 * beta) / np.abs(1 + 1j * f / fcf)
ax.loglog(f, A, color="black", lw=2, ls="--", label="負帰還なし")
ax.loglog(f, Af, color="black", lw=2, label="負帰還あり")
ax.plot([fc, fc], [5, A0 / np.sqrt(2)], color="black", lw=0.8, ls=":")
ax.plot([fcf, fcf], [5, Af.max() / np.sqrt(2)], color="black", lw=0.8, ls=":")
ax.annotate("", xy=(fcf, 12), xytext=(fc, 12),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(fc * 1.2, 16, "帯域が広がる", fontsize=12)
ax.annotate("", xy=(3, 110), xytext=(3, 900),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(4, 280, "利得が下がる", fontsize=12)
ax.set_xticks([])
ax.set_yticks([])
ax.minorticks_off()
ax.set_xlabel("周波数 →")
ax.set_ylabel("増幅度 →")
ax.set_ylim(5, 2000)
ax.legend(frameon=False, fontsize=11, loc="upper right")
save(fig)
