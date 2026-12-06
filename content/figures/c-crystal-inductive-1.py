from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
r = 0.3  # C1/C0 を誇張して描く
w = np.linspace(0.6, 1.6, 400)
xs = w - 1 / w
xc0 = r / w
ax.plot(w, xs, color="black", lw=2)
ax.plot(w, xc0, color="black", lw=1.4, ls="--")
ax.axhline(0, color="black", lw=0.9)
wp = np.sqrt(1 + r)
ax.plot([wp, wp], [-1.2, r / wp], color="black", lw=0.8, ls=":")
ax.plot([wp], [r / wp], "o", color="black")
ax.text(1.05, 0.85, "$\\omega L_1 - \\frac{1}{\\omega C_1}$", fontsize=14)
ax.text(0.66, 0.6, "$\\frac{1}{\\omega C_0}$", fontsize=14)
ax.text(wp + 0.03, 0.05, "交点が $f_p$", fontsize=12)
ax.set_xlim(0.6, 1.6)
ax.set_ylim(-1.2, 1.1)
ax.set_xticks([1, wp])
ax.set_xticklabels(["$f_s$", "$f_p$"])
ax.set_yticks([])
ax.set_xlabel("周波数")
ax.set_ylabel("リアクタンス")
save(fig)
