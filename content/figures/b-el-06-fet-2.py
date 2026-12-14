from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
v = np.linspace(-3, 4, 300)
dep = np.where(v > -2, 0.25 * (v + 2) ** 2, 0)
enh = np.where(v > 1, 0.25 * (v - 1) ** 2, 0)
ax.plot(v, dep, color="black", lw=2, ls="--")
ax.plot(v, enh, color="black", lw=2.4)
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
ax.annotate("デプレション形\n0 V で流れ\n負の電圧で減る", xy=(-1.0, 0.25), xytext=(-3.1, 2.4),
            fontsize=11, arrowprops=dict(arrowstyle="->", color="black"))
ax.annotate("エンハンスメント形\n0 V では0\n正の電圧で流れだす", xy=(2.8, 0.81), xytext=(1.9, 2.6),
            fontsize=11, arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(-3.2, 4.6)
ax.set_ylim(-0.3, 4.0)
ax.set_xticks([0])
ax.set_xticklabels(["0"])
ax.set_yticks([])
ax.set_xlabel("ゲート電圧 $V_{GS}$ →")
ax.set_ylabel("ドレーン電流 $I_D$ →")
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)
save(fig)
