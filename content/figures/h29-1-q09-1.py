from figlib import plot, save
import numpy as np

# ひずみ波 i = 6 sin ωt + 2 sin 3ωt を基本波と第3高調波に分ける
fig, ax = plot(5.0, 3.4)
t = np.linspace(0, 2 * np.pi, 600)
i1 = 6 * np.sin(t)
i3 = 2 * np.sin(3 * t)
ax.plot(t, i1 + i3, color="black", lw=2.4, label="$i$")
ax.plot(t, i1, color="black", lw=1.2, ls="--", label="$6\\sin\\omega t$")
ax.plot(t, i3, color="black", lw=1.2, ls=":", label="$2\\sin 3\\omega t$")
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks([])
ax.set_yticks([-6, 0, 6])
ax.set_xlabel("時間")
ax.set_ylabel("電流 [A]")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-8, 11)
ax.legend(loc="upper right", fontsize=10, frameon=False, ncol=3)
save(fig)
