from figlib import plot, save
import numpy as np

# 容量性リアクタンスは周波数に反比例する
fig, ax = plot(4.6, 3.4)
f = np.linspace(20, 120, 300)
ax.plot(f, 150 / f, color="black", lw=2)
for fx, lab in [(50, "3 Ω"), (60, "2.5 Ω")]:
    y = 150 / fx
    ax.plot([fx, fx], [0, y], color="black", lw=1, ls=":")
    ax.plot([20, fx], [y, y], color="black", lw=1, ls=":")
    ax.plot(fx, y, "o", color="black")
    ax.text(fx + 3, y + 0.25, lab, fontsize=13)
ax.set_xlim(20, 120)
ax.set_ylim(0, 7.5)
ax.set_xticks([50, 60, 100])
ax.set_yticks([])
ax.set_xlabel("周波数 $f$ [Hz]")
ax.set_ylabel("$X_C = 1/(2\\pi f C)$")
save(fig)
