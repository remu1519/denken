from figlib import plot, save
import numpy as np

# 並列 LC の枝電流と合計電流の大きさ。V = 1 V、L = 1 mH、C = 10 μF
L, C = 1e-3, 10e-6
fig, ax = plot(5.0, 3.8)
w = np.linspace(2, 35, 600)  # krad/s
iL = 1 / (w * 1e3 * L)
iC = w * 1e3 * C
net = np.abs(iC - iL)
ax.plot(w, iL, color="black", lw=1.2, ls="--")
ax.plot(w, iC, color="black", lw=1.2, ls=":")
ax.plot(w, net, color="black", lw=2.4)
for wk, name in ((5, "$I_1$"), (10, "$I_2$"), (30, "$I_3$")):
    v = abs(wk * 1e3 * C - 1 / (wk * 1e3 * L))
    ax.plot([wk], [v], "o", color="black", ms=7)
ax.text(6.0, 0.19, "$I_1$ = 0.15 A", fontsize=11, va="bottom")
ax.text(12.8, 0.004, "$I_2$ ≒ 0", fontsize=11, va="bottom")
ax.text(30, 0.225, "$I_3$ ≒ 0.27 A", fontsize=11, ha="center", va="top")
ax.text(2.6, 0.42, "コイル側 $1/\\omega L$", fontsize=11)
ax.text(34, 0.36, "コンデンサ側\n$\\omega C$", fontsize=11, ha="right")
ax.text(18, 0.06, "合計 $|\\omega C - 1/\\omega L|$", fontsize=11)
ax.set_xlim(0, 36)
ax.set_ylim(0, 0.5)
ax.set_xticks([5, 10, 30])
ax.set_yticks([0, 0.1, 0.2, 0.3])
ax.set_xlabel("$\\omega$ [krad/s]")
ax.set_ylabel("電流 [A]")
save(fig)
