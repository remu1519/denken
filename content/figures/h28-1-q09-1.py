from figlib import plot, save
import numpy as np

# L1 と (C // L2) の直列。合成リアクタンスが 0 になる ω1 と、並列部が ∞ になる ω2
L1, L2, C = 0.4e-3, 0.2e-3, 8e-6
fig, ax = plot(5.0, 3.8)
w = np.linspace(0.3e4, 4.5e4, 2000)
xl1 = w * L1
xp = w * L2 / (1 - w**2 * L2 * C)
xt = xl1 + xp
w2 = 1 / np.sqrt(L2 * C)
for mask in (w < w2 - 300, w > w2 + 300):
    ax.plot(w[mask] / 1e4, xp[mask], color="black", lw=1.2, ls=":")
    ax.plot(w[mask] / 1e4, xt[mask], color="black", lw=2.4)
ax.plot(w / 1e4, xl1, color="black", lw=1.2, ls="--")
ax.axhline(0, color="black", lw=0.8)
ax.axvline(w2 / 1e4, color="0.5", lw=0.8)
w1 = np.sqrt((L1 + L2) / (L1 * L2 * C))
ax.plot([w1 / 1e4], [0], "o", color="black", ms=7)
ax.annotate("$\\omega_1$ 直列共振\n合計 0", xy=(w1 / 1e4, 0), xytext=(3.2, -18),
            fontsize=11, va="top", arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.text(w2 / 1e4 - 0.08, -24, "$\\omega_2$ 並列共振\n並列部 ∞", fontsize=11, ha="right")
ax.text(3.9, 19, "$\\omega L_1$", fontsize=12)
ax.text(1.45, 11, "合計", fontsize=12)
ax.text(4.45, -8, "並列部", fontsize=12, ha="right", va="top")
ax.set_xlim(0.3, 4.5)
ax.set_ylim(-30, 30)
ax.set_xticks([1, 2, 2.5, 3, 4])
ax.set_xticklabels(["1", "2", "2.5", "", "4"])
ax.set_yticks([0])
ax.set_xlabel("$\\omega$ [$\\times 10^4$ rad/s]")
ax.set_ylabel("リアクタンス [Ω]")
save(fig)
