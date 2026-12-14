from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.6)
f = np.linspace(0.001, 1, 400)
ax.plot(f, 2.0 * f, color="black", lw=2)
fc = np.linspace(0.12, 1, 400)
ax.plot(fc, 0.32 / fc, color="black", lw=2, ls="--")
f0 = np.sqrt(0.32 / 2.0)
ax.plot([f0, f0], [0, 2.0 * f0], color="black", lw=1, ls=":")
ax.plot([f0], [2.0 * f0], "o", color="black", ms=6)
ax.set_xlim(0, 1.08)
ax.set_ylim(0, 2.5)
ax.set_xticks([f0])
ax.set_xticklabels(["$f_0$"], fontsize=14)
ax.set_yticks([])
ax.text(1.08, -0.06, "周波数 $f$", ha="right", va="top", fontsize=13)
ax.text(0.0, 2.52, "リアクタンス [Ω]", ha="left", va="bottom", fontsize=13)
ax.text(0.78, 1.45, "$X_L$", ha="left", va="top", fontsize=15)
ax.text(0.85, 0.5, "$X_C$", ha="left", va="center", fontsize=15)
ax.annotate("$X_L = X_C$", xy=(f0, 2.0 * f0), xytext=(0.52, 0.2), fontsize=13, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color="black", lw=1))
save(fig)
