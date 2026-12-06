from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
t = np.linspace(0, 1, 400)
v = 3.6 * np.sin(np.pi * t) + 0.3
ax.plot(t, v, color="black", lw=1.2, ls="--", label="元の連続な値")
ts = np.linspace(0, 1, 13)
vs = np.floor(3.6 * np.sin(np.pi * ts) + 0.3 + 0.5)
ax.step(ts, vs, where="post", color="black", lw=2.2, label="量子化した値")
ax.set_xlim(0, 1)
ax.set_ylim(0, 5.2)
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_xticks([])
ax.set_xlabel("時間")
ax.set_ylabel("段階")
ax.legend(loc="upper right", fontsize=10, frameon=False)
save(fig)
