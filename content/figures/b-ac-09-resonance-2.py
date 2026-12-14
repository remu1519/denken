from figlib import plot, save
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.2))
w = np.linspace(0.2, 3, 600)
R = 0.25
# 直列 RLC  L=C=1
x = w - 1 / w
i_s = 1 / np.sqrt(R**2 + x**2)
# 並列 LC に小さな R
i_p = np.sqrt((1 / 4) ** 2 + (w - 1 / w) ** 2)
for ax, y, title in [(axes[0], i_s / i_s.max(), "直列共振"), (axes[1], i_p / i_p.max(), "並列共振")]:
    ax.plot(w, y, color="black", lw=2)
    ax.axvline(1, color="black", lw=1, ls=":")
    ax.set_xlim(0.2, 3)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([1])
    ax.set_xticklabels(["$f_0$"], fontsize=14)
    ax.set_yticks([])
    ax.set_title(title, fontsize=14)
    ax.set_xlabel("周波数 $f$", fontsize=12)
axes[0].set_ylabel("電源の電流", fontsize=12)
axes[0].text(1.12, 1.0, "最大", ha="left", va="center", fontsize=13)
axes[1].text(1.0, 0.3, "最小", ha="center", va="center", fontsize=13)
fig.tight_layout()
save(fig)
