from figlib import plot, save
import numpy as np

# 磁化曲線の上の動作点と、原点から引いた直線の傾き = μ
fig, ax = plot(5.0, 3.6)
H = np.linspace(0, 9000, 300)
B = 1.28 / np.tanh(4000 / 3600) * np.tanh(H / 3600)
ax.plot(H, B, color="black", lw=1.6)
H0, B0 = 4000, 1.28
ax.plot([0, 6000], [0, B0 / H0 * 6000], color="black", lw=1.2, ls="--")
ax.plot(H0, B0, "o", color="black", ms=6)
ax.plot([H0, H0], [0, B0], color="black", lw=0.8, ls=":")
ax.plot([0, H0], [B0, B0], color="black", lw=0.8, ls=":")
ax.text(4300, 1.12, "動作点", fontsize=13, va="top")
ax.text(5200, 1.95, r"傾き $\mu = \frac{B}{H}$", fontsize=14, ha="left")
ax.set_xticks([0, 4000, 8000])
ax.set_xticklabels(["0", "4000", "8000"])
ax.set_yticks([0, 1.28])
ax.set_yticklabels(["0", "1.28"])
ax.set_xlabel("$H$ [A/m]")
ax.set_ylabel("$B$ [T]")
ax.set_xlim(0, 9000)
ax.set_ylim(0, 2.2)
save(fig)
