from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 4.0)
t = np.linspace(0, 1, 400)
ax.plot(t, np.sin(2 * np.pi * t), color="black", lw=1.0, ls=":")
ax.plot(t, 3 * np.sin(2 * np.pi * t), color="black", lw=2.0)
ax.plot(t, 1.5 * np.sin(4 * np.pi * t), color="black", lw=1.2, ls="--")
ax.axhline(0, color="black", lw=0.6)
ax.text(0.27, 3.15, "$3E$, $f$：$3\\Phi_m$", fontsize=13)
ax.text(0.58, 1.95, "$3E$, $2f$：$1.5\\Phi_m$", fontsize=13)
ax.annotate("$E$, $f$：$\\Phi_m$", xy=(0.17, 0.88), xytext=(0.03, -2.4), fontsize=12,
            arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.set_xlim(0, 1)
ax.set_ylim(-3.4, 3.9)
ax.set_xticks([])
ax.set_yticks([0, 1, 1.5, 3])
ax.set_yticklabels(["0", "1", "1.5", "3"])
ax.set_xlabel("時間 $t$")
ax.set_ylabel("磁束 / $\\Phi_m$")
save(fig)
