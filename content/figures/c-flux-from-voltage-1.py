from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.4)
t = np.linspace(0, 1, 400)
ax.plot(t, np.sin(2 * np.pi * t), color="black", lw=2.0)
ax.plot(t, np.cos(2 * np.pi * t), color="black", lw=1.2, ls="--")
ax.axhline(0, color="black", lw=0.6)
ax.plot([0.5, 0.5], [0, -1], "o", color="black", ms=5)
ax.plot([0.5, 0.5], [0, -1], color="black", lw=0.8, ls=":")
ax.annotate("$\\Phi$ の傾きが最大の瞬間に\n$e$ の大きさも最大", xy=(0.505, 0.03), xytext=(0.45, 0.62),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.text(0.15, 1.08, "磁束 $\\Phi$", fontsize=13)
ax.text(0.80, 1.08, "電圧 $e$", fontsize=13)
ax.set_xlim(0, 1)
ax.set_ylim(-1.4, 1.4)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間 $t$")
save(fig)
