from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.6)
f = np.linspace(0.001, 1, 400)
ax.plot(f, 2.2 * f, color="black", lw=2)
fc = np.linspace(0.075, 1, 400)
ax.plot(fc, 0.18 / fc, color="black", lw=2, ls="--")
ax.set_xlim(0, 1.08)
ax.set_ylim(0, 2.5)
ax.set_xticks([0])
ax.set_xticklabels(["0\n直流"], fontsize=12)
ax.set_yticks([])
ax.text(1.08, -0.06, "周波数 $f$", ha="right", va="top", fontsize=13)
ax.text(0.0, 2.52, "リアクタンス [Ω]", ha="left", va="bottom", fontsize=13)
ax.text(0.76, 1.35, "$X_L = 2\\pi f L$  比例", ha="left", va="top", fontsize=13)
ax.text(0.6, 0.55, "$X_C = \\dfrac{1}{2\\pi f C}$  反比例", ha="left", va="center", fontsize=13)
ax.text(0.1, 2.25, "$f=0$ で $X_C$ は\n限りなく大きい", ha="left", va="center", fontsize=11)
save(fig)
