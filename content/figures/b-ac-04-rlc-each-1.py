from figlib import plot, save
import numpy as np

fig, ax = plot(6.4, 3.8)
x = np.linspace(0, 2.2 * np.pi, 500)
ax.plot(x, np.cos(x), color="black", lw=2)            # 電圧 v
ax.plot(x, np.sin(x), color="black", lw=2, ls="--")   # 電流 i
ax.axhline(0, color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 2.35 * np.pi)
ax.set_ylim(-1.3, 2.1)
ax.set_xticks([])
ax.set_yticks([])
ax.text(2.35 * np.pi, -0.08, "時間 $t$", ha="right", va="top", fontsize=13)

# 電流の傾きが最大の点に接線
t = np.linspace(-0.75, 0.3, 2)
ax.plot(2 * np.pi + t, t, color="black", lw=1.4)
ax.plot([2 * np.pi, 2 * np.pi], [0, 1.0], color="black", lw=1, ls=":")
ax.text(2 * np.pi, 1.12, "電流が最も急に増える\n→ 電圧は山", ha="center", va="bottom", fontsize=11.5)

# 電流の山
ax.plot([np.pi / 2, np.pi / 2], [0, 1.0], color="black", lw=1, ls=":")
ax.plot([np.pi / 2 - 0.4, np.pi / 2 + 0.4], [1.0, 1.0], color="black", lw=1.2)
ax.text(np.pi / 2, 1.12, "電流の山は傾き0\n→ 電圧は0", ha="center", va="bottom", fontsize=11.5)

ax.plot([0.08 * np.pi, 0.22 * np.pi], [-1.15, -1.15], color="black", lw=2)
ax.text(0.25 * np.pi, -1.15, "コイルの電圧 $v$", ha="left", va="center", fontsize=12)
ax.plot([0.08 * np.pi, 0.22 * np.pi], [-0.82, -0.82], color="black", lw=2, ls="--")
ax.text(0.25 * np.pi, -0.82, "電流 $i$", ha="left", va="center", fontsize=12)
save(fig)
