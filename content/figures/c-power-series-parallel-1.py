from figlib import plot, save
import numpy as np

fig, ax = plot()
r = np.linspace(0.5, 4, 200)
ax.plot(r, r, color="black", lw=2.2)
ax.plot(r, 1 / r, color="black", lw=2.2, ls="--")
ax.text(3.0, 3.25, "直列 $P = I^2R$", fontsize=15, ha="right")
ax.text(1.5, 0.95, "並列 $P = V^2/R$", fontsize=15)
ax.set_xlim(0, 4.2)
ax.set_ylim(0, 4.2)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("抵抗 $R$", fontsize=14)
ax.set_ylabel("消費電力 $P$", fontsize=14)
save(fig)
