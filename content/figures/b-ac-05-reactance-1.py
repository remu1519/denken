from figlib import plot, save
import numpy as np

fig, ax = plot(6.0, 3.7)
t = np.linspace(0, 1, 500)
ax.plot(t, np.sin(2 * np.pi * t), color="black", lw=2)
ax.plot(t, np.sin(4 * np.pi * t), color="black", lw=1.6, ls="--")
ax.plot([0, 1.1], [0, 0], color="black", lw=1)
# 0 から山までにかかる時間
ax.plot([0.125, 0.125], [0, 1.0], color="black", lw=0.8, ls=":")
ax.plot([0.25, 0.25], [0, 1.0], color="black", lw=0.8, ls=":")
ax.spines["bottom"].set_visible(False)
ax.spines["left"].set_position(("data", 0))
ax.set_xlim(-0.15, 1.12)
ax.set_ylim(-1.5, 1.45)
ax.set_xticks([])
ax.set_yticks([])
ax.text(1.12, -0.15, "時間 $t$", ha="right", va="top", fontsize=13)
ax.text(0.33, 1.08, "周波数 $f$", ha="center", va="bottom", fontsize=13)
ax.text(0.68, 1.08, "周波数 $2f$", ha="center", va="bottom", fontsize=13)
ax.text(0.02, -1.32, "$2f$ は同じ高さを半分の時間で上る", ha="left", va="center", fontsize=12)
ax.text(-0.03, 1.0, "$I_m$", ha="right", va="center", fontsize=13)
save(fig)
