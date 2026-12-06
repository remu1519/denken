from figlib import plot, save
import numpy as np

# 大きさ 1 の電流が 2 本、位相が 90° ずれると和の最大値は √2
fig, ax = plot(5.0, 3.4)
t = np.linspace(0, 2 * np.pi, 400)
i1 = np.sin(t)
i2 = np.sin(t + np.pi / 2)
ax.plot(t, i1, color="black", lw=1.2, ls="--", label="$i_1$")
ax.plot(t, i2, color="black", lw=1.2, ls=":", label="$i_2$")
ax.plot(t, i1 + i2, color="black", lw=2.4, label="$i_1 + i_2$")
ax.axhline(0, color="black", lw=0.8)
ax.axhline(np.sqrt(2), color="0.5", lw=0.8)
ax.axhline(1, color="0.7", lw=0.8)
ax.text(2 * np.pi + 0.1, np.sqrt(2), "$\\sqrt{2}$", va="center", fontsize=13)
ax.text(2 * np.pi + 0.1, 1, "1", va="center", fontsize=13)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1.6, 2.1)
ax.legend(loc="upper right", fontsize=11, frameon=False, ncol=3)
save(fig)
