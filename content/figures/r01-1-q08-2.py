from figlib import plot, save
import numpy as np

# 直流分と交流分の実効値は直角三角形の2辺のように合成する
fig, ax = plot(5.0, 3.6)
a = 10.0
b = 10.0 * np.sqrt(2)
ax.plot([0, a], [0, 0], color="black", lw=2.4)
ax.plot([a, a], [0, b], color="black", lw=2.4)
ax.plot([0, a], [0, b], color="black", lw=2.4, ls="--")
s = 0.9
ax.plot([a - s, a - s, a], [0, s, s], color="black", lw=1.0)
ax.text(a / 2, -1.4, "直流分 10 A", ha="center", va="top", fontsize=14)
ax.text(a + 0.6, b / 2, "交流分\n$10\\sqrt{2}$ A", ha="left", va="center", fontsize=14)
ax.text(a / 2 - 1.0, b / 2 + 0.8, "合計の実効値\n$10\\sqrt{3}$ A", ha="right", va="center", fontsize=14)
ax.set_xlim(-8, 17)
ax.set_ylim(-4, b + 1)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
