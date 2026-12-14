from figlib import plot, save
import numpy as np

fig, ax = plot(5.8, 3.6)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)

t = np.linspace(1.2, 6.5, 400)
dc = 3.0
sig = 0.8 * np.sin(2 * np.pi * (t - 1.2) / 2.6)
ax.plot(t, dc + sig, color="black", lw=2.2)
ax.plot([0, 6.5], [dc, dc], color="black", lw=1.2, ls="--")
ax.text(4.45, dc + 1.1, "実際の電流", ha="center", va="bottom", fontsize=13)
ax.text(6.8, dc, "直流 = 動作点", ha="left", va="center", fontsize=13)

both = dict(arrowstyle="<|-|>", color="black", lw=1.0, mutation_scale=10)
# 直流の高さ
ax.annotate("", xy=(0.5, dc), xytext=(0.5, 0), arrowprops=both)
ax.text(0.65, 1.5, "直流分", ha="left", va="center", fontsize=12)
# 信号の振れ幅
ax.annotate("", xy=(1.85, dc + 0.8), xytext=(1.85, dc), arrowprops=both)
ax.text(1.85, dc + 1.0, "信号分", ha="center", va="bottom", fontsize=12)

ax.text(10, 0.15, "時間", ha="right", va="bottom", fontsize=13)
ax.text(0.15, 6, "$i_C$", ha="left", va="top", fontsize=13)
save(fig)
