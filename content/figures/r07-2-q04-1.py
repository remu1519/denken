from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
ax.set_aspect("equal")
ax.axis("off")
arrow = dict(arrowstyle="-|>", lw=1.6, color="black", mutation_scale=16)

th = np.linspace(0, np.pi / 2, 200)
# 外側の弧 r = 1 (太線)、内側の弧 r = 0.5 (太線)
ax.plot(np.cos(th), np.sin(th), color="black", lw=2.8)
ax.plot(0.5 * np.cos(th), 0.5 * np.sin(th), color="black", lw=2.8)
# 直線部分 (点線: 磁界を作らない)
ax.plot([0, 0], [0.5, 1], color="black", lw=1.6, ls=":")
ax.plot([0.5, 1], [0, 0], color="black", lw=1.6, ls=":")

# 電流の向き
a = np.pi / 4
ax.annotate("", xy=(np.cos(a - 0.05), np.sin(a - 0.05)),
            xytext=(np.cos(a + 0.05), np.sin(a + 0.05)), arrowprops=arrow)
ax.annotate("", xy=(0.5 * np.cos(a + 0.1), 0.5 * np.sin(a + 0.1)),
            xytext=(0.5 * np.cos(a - 0.1), 0.5 * np.sin(a - 0.1)), arrowprops=arrow)

# 中心 O
ax.plot(0, 0, "o", color="black", ms=6)
ax.text(-0.05, -0.05, "O", ha="right", va="top", fontsize=14)

# ラベル
ax.text(0.62, 1.02, "外側 時計回り\n$\\frac{1}{4}\\cdot\\frac{16}{2\\times 1} = 2$ 裏向き",
        fontsize=11, ha="left", va="bottom")
ax.text(-0.08, 0.28, "内側 反時計回り\n$\\frac{1}{4}\\cdot\\frac{16}{2\\times 0.5} = 4$ 表向き",
        fontsize=11, ha="right", va="center")
ax.text(-0.08, 0.8, "直線は 0", fontsize=11, ha="right", va="center")
ax.text(0.75, -0.08, "直線は 0", fontsize=11, ha="center", va="top")

ax.set_xlim(-1.05, 1.75)
ax.set_ylim(-0.3, 1.45)
save(fig)
