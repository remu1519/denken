from figlib import plot, save
import numpy as np

# コンデンサ: 電流は電圧より 90° 進む。積 p = v i は正負が同じ面積で平均 0
fig, ax = plot(5.0, 3.4)
t = np.linspace(0, 2 * np.pi, 400)
v = np.sin(t)
i = np.cos(t)
p = v * i
ax.plot(t, v, color="black", lw=1.2, ls="--", label="電圧 $v$")
ax.plot(t, i, color="black", lw=1.2, ls=":", label="電流 $i$")
ax.plot(t, p, color="black", lw=2.2, label="電力 $p = vi$")
ax.fill_between(t, p, 0, where=p > 0, color="0.6", alpha=0.6)
ax.fill_between(t, p, 0, where=p < 0, color="0.85", alpha=0.8)
ax.axhline(0, color="black", lw=0.8)
ax.text(np.pi / 4, 0.2, "充電", ha="center", fontsize=12)
ax.text(3 * np.pi / 4, -0.3, "放電", ha="center", fontsize=12)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1.2, 1.7)
ax.legend(loc="upper right", fontsize=10, frameon=False, ncol=3)
save(fig)
