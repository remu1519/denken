from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
t = np.linspace(0, 4, 400)
# p = i^2 R = (V^2/R) e^{-2t/CR}; V = C = 1
for R, ls, lw, lab in [(1, "-", 2, "$R$"), (2, "--", 1.6, "$2R$")]:
    p = (1 / R) * np.exp(-2 * t / R)
    ax.plot(t, p, color="black", ls=ls, lw=lw)
ax.fill_between(t, np.exp(-2 * t), color="black", alpha=0.12)
ax.text(0.12, 0.88, "$R$: 出だし $\\frac{V^2}{R}$、早く尽きる", fontsize=12)
ax.text(1.3, 0.3, "$2R$: 出だし半分、2倍長く続く", fontsize=12)
ax.text(2.2, 0.62, "面積はどちらも $\\frac{1}{2}CV^2$", fontsize=12)
ax.set_xlim(0, 4)
ax.set_ylim(0, 1.05)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間 $t$")
ax.set_ylabel("抵抗の消費電力 $i^2R$")
save(fig)
