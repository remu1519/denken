from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.8)
t = np.linspace(0, 2 * np.pi, 400)
for Hm, Bm, ls, lw in [(3.0, 1.0, "-", 2.2), (1.7, 0.62, "--", 1.6)]:
    H = Hm * np.sin(t)
    B = Bm * np.tanh(2.0 * np.sin(t - 0.55)) / np.tanh(2.0)
    ax.plot(H, B, color="black", ls=ls, lw=lw)
ax.plot([3.0], [0.97], "o", color="black", ms=7)
ax.text(2.55, 1.07, "電流最大", fontsize=12)
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
ax.text(-3.6, 0.72, "$f$ 低下\n$B_m$ 増 → 面積大", fontsize=12)
ax.text(0.6, -1.2, "$V$ 低下\n$B_m$ 減 → 面積小", fontsize=12)
ax.annotate("", xy=(0.5, -0.33), xytext=(0.85, -0.85),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.set_xlim(-3.7, 3.7)
ax.set_ylim(-1.3, 1.3)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("$H$")
ax.set_ylabel("$B$")
save(fig)
