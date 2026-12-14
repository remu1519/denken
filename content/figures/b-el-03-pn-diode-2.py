from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.8)
ax.spines["left"].set_position("zero")
ax.spines["bottom"].set_position("zero")
ax.set_xticks([])
ax.set_yticks([])

v = np.linspace(0, 0.84, 200)
i = 0.02 * (np.exp(v / 0.13) - 1)
ax.plot(v, i, color="black", lw=2)
ax.plot([-2.2, 0], [-0.06, -0.06], color="black", lw=2)
ax.plot([-2.2, -2.25], [-0.06, -2.0], color="black", lw=2)

ax.set_xlim(-3.2, 1.7)
ax.set_ylim(-2.2, 2.6)
ax.text(1.7, -0.15, "電圧", ha="right", va="top", fontsize=12)
ax.text(0.08, 2.55, "電流", ha="left", va="top", fontsize=12)
ax.text(0.95, 1.3, "順方向\nよく流れる", ha="left", va="center", fontsize=12)
ax.text(-1.1, 0.2, "逆方向\nほぼ0", ha="center", va="bottom", fontsize=12)
ax.text(-2.05, -1.2, "降伏\n電圧が\nほぼ一定", ha="left", va="center", fontsize=11)
save(fig)
