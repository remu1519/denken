from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
v = np.linspace(-3, 4, 300)
dep = np.where(v > -2, 0.25 * (v + 2) ** 2, 0)
enh = np.where(v > 1, 0.25 * (v - 1) ** 2, 0)
ax.plot(v, dep, color="black", lw=2, ls="--")
ax.plot(v, enh, color="black", lw=2.4)
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
ax.annotate("デプレション形\n0 V でも流れる", xy=(0, 1.0), xytext=(-3.0, 2.6),
            fontsize=11, arrowprops=dict(arrowstyle="->", color="black"))
ax.annotate("エンハンスメント形\n正の電圧で\nはじめて流れる", xy=(2.6, 0.64), xytext=(2.2, 2.5),
            fontsize=11, arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(-3.1, 4.6)
ax.set_ylim(-0.3, 4.0)
ax.set_xticks([0])
ax.set_xticklabels(["0"])
ax.set_yticks([])
ax.set_xlabel("ゲート電圧 $V_{GS}$ →")
ax.set_ylabel("ドレーン電流 $I_D$ →")
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)
save(fig)
