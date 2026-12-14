from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
H = np.linspace(0, 5, 200)
B = np.tanh(H / 1.2) * 1.5
ax.plot(H, B, color="black", lw=2.0)
ax.plot([0, 1.25], [0, 1.25 * 1.25], color="black", lw=1.2, ls="--")
ax.axhline(1.5, color="black", lw=0.8, ls=":")
ax.text(4.9, 1.58, "飽和", ha="right", va="bottom", fontsize=14)
ax.text(0.95, 1.62, "$\\mu$ 一定なら", ha="left", va="bottom", fontsize=13)
ax.text(3.0, 0.95, "鉄の磁化曲線", ha="left", va="center", fontsize=14)
ax.set_xlim(0, 5.2)
ax.set_ylim(0, 1.95)
ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel("磁界の強さ $H$ [A/m]", fontsize=14)
ax.set_ylabel("磁束密度 $B$ [T]", fontsize=14)
save(fig)
