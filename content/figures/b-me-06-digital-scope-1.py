from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.4)
t = np.linspace(0, 1, 400)
v = 6.5 * np.sin(np.pi * t) + 0.4
ax.plot(t, v, color="black", lw=1.2, ls="--", label="入力の電圧")
ts = np.linspace(0, 1, 11)
vs = np.round(6.5 * np.sin(np.pi * ts) + 0.4)
ax.step(ts, vs, where="post", color="black", lw=2.2, label="数に直した値")
ax.plot(ts[:-1], vs[:-1], "o", color="black", ms=4)
ax.set_xlim(0, 1)
ax.set_ylim(0, 8.6)
ax.set_yticks(range(8))
ax.set_xticks([])
ax.set_xlabel("時間")
ax.set_ylabel("段  3ビットで8段")
ax.legend(loc="upper right", fontsize=10, frameon=False)
save(fig)
