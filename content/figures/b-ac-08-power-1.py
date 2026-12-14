from figlib import plot, save
import numpy as np

fig, ax = plot(6.4, 3.8)
x = np.linspace(0, 2 * np.pi, 600)
v = np.sin(x)
i = np.sin(x - np.pi / 2)
p = v * i
ax.plot(x, v, color="black", lw=1.4)
ax.plot(x, i, color="black", lw=1.4, ls="--")
ax.plot(x, p, color="black", lw=2.6)
ax.fill_between(x, p, 0, where=p > 0, color="black", alpha=0.18, lw=0)
ax.fill_between(x, p, 0, where=p < 0, color="black", alpha=0.05, hatch="///", lw=0)
ax.axhline(0, color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 2.25 * np.pi)
ax.set_ylim(-1.55, 1.75)
ax.set_xticks([])
ax.set_yticks([])
ax.text(2.07 * np.pi, 0, "時間", ha="left", va="center", fontsize=12)

ax.text(np.pi * 0.75, 0.22, "受け取る", ha="center", va="center", fontsize=11)
ax.text(np.pi * 1.25, -0.22, "返す", ha="center", va="center", fontsize=11)

ax.plot([0.05 * np.pi, 0.17 * np.pi], [1.55, 1.55], color="black", lw=1.4)
ax.text(0.2 * np.pi, 1.55, "電圧 $v$", ha="left", va="center", fontsize=12)
ax.plot([0.62 * np.pi, 0.74 * np.pi], [1.55, 1.55], color="black", lw=1.4, ls="--")
ax.text(0.77 * np.pi, 1.55, "電流 $i$", ha="left", va="center", fontsize=12)
ax.plot([1.2 * np.pi, 1.32 * np.pi], [1.55, 1.55], color="black", lw=2.6)
ax.text(1.35 * np.pi, 1.55, "電力 $p = vi$", ha="left", va="center", fontsize=12)
save(fig)
