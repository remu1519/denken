from figlib import plot, save
import numpy as np

fig, ax = plot(6.0, 3.4)
t = np.linspace(0, 1, 400)
v = np.sin(2 * np.pi * t)
ax.plot(t, v, color="black", lw=2)
th = t[t <= 0.5]
ax.fill_between(th, np.sin(2 * np.pi * th), 0, color="black", alpha=0.12, lw=0)
avg = 2 / np.pi
rms = 1 / np.sqrt(2)
ax.plot([0, 0.5], [avg, avg], color="black", lw=1.2, ls="--")
ax.plot([0, 0.5], [rms, rms], color="black", lw=1.2, ls=":")
ax.axhline(0, color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 1.18)
ax.set_ylim(-1.15, 1.2)
ax.set_xticks([])
ax.set_yticks([1, 0, -1])
ax.set_yticklabels(["$V_m$", "0", "$-V_m$"], fontsize=15)
ax.text(0.52, rms + 0.03, "実効値 $0.707V_m$", ha="left", va="bottom", fontsize=12)
ax.text(0.52, avg - 0.03, "平均値 $0.637V_m$", ha="left", va="top", fontsize=12)
ax.text(0.25, 0.25, "半周期", ha="center", va="center", fontsize=12)
ax.text(1.18, -0.06, "時間 $t$", ha="right", va="top", fontsize=13)
save(fig)
