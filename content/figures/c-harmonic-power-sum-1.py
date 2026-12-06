from figlib import plot, save
import numpy as np

# sin ωt × sin 3ωt は正と負が同じ面積で、1周期の平均が 0
fig, ax = plot(5.0, 3.4)
t = np.linspace(0, 2 * np.pi, 600)
p = np.sin(t) * np.sin(3 * t)
ax.plot(t, np.sin(t), color="black", lw=1.2, ls="--", label="$\\sin\\omega t$")
ax.plot(t, np.sin(3 * t), color="black", lw=1.2, ls=":", label="$\\sin 3\\omega t$")
ax.plot(t, p, color="black", lw=2.2, label="積")
ax.fill_between(t, p, 0, where=p > 0, color="0.6", alpha=0.6)
ax.fill_between(t, p, 0, where=p < 0, color="0.85", alpha=0.8)
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1.2, 1.7)
ax.legend(loc="upper right", fontsize=10, frameon=False, ncol=3)
save(fig)
