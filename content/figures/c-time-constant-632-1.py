from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
t = np.linspace(0, 3, 300)
ax.plot(t, 1 - np.exp(-t), color="black", lw=2)
ax.plot([0, 1], [0, 1], color="black", lw=1.2, ls="--")
ax.plot([0, 3], [1, 1], color="black", lw=0.8, ls=":")
ax.plot([1, 1], [0, 1], color="black", lw=0.8, ls=":")
ax.plot(1, 0.632, "o", color="black", ms=5)
ax.text(1.08, 0.55, "0.632", fontsize=12)
ax.annotate("最初の勢いのままなら\n$\\tau$ で到達", xy=(0.6, 0.6), xytext=(1.35, 0.2),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.set_xlim(0, 3)
ax.set_ylim(0, 1.1)
ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(["0", "$\\tau$", "$2\\tau$", "$3\\tau$"])
ax.set_yticks([0, 1])
ax.set_yticklabels(["0", "$E/R$"])
ax.set_xlabel("時間 $t$")
ax.set_ylabel("電流 $i$")
save(fig)
