from figlib import plot, save
import numpy as np

fig, ax = plot(6.0, 3.4)
t = np.linspace(0, 1, 400)
p = np.sin(2 * np.pi * t) ** 2
ax.plot(t, p, color="black", lw=2)
ax.fill_between(t, p, 0.5, where=p > 0.5, color="black", alpha=0.15, lw=0)
ax.fill_between(t, p, 0.5, where=p < 0.5, facecolor="none", hatch="///", edgecolor="black", lw=0)
ax.plot([0, 1], [0.5, 0.5], color="black", lw=1.2, ls="--")
ax.plot([0, 1.15], [0, 0], color="black", lw=1)
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, 1.15)
ax.set_ylim(-0.12, 1.25)
ax.set_xticks([])
ax.set_yticks([1, 0.5, 0])
ax.set_yticklabels(["最大", "半分", "0"], fontsize=14)
ax.text(1.15, -0.03, "時間 $t$", ha="right", va="top", fontsize=13)
ax.text(-0.03, 1.25, "発熱の勢い", ha="right", va="bottom", fontsize=13)
ax.text(1.02, 0.5, "平均", ha="left", va="center", fontsize=13)
ax.text(0.25, 1.06, "山を削って", ha="center", va="bottom", fontsize=12)
ax.text(0.5, 0.2, "谷を埋める", ha="center", va="center", fontsize=12,
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
save(fig)
