from figlib import plot, save
import matplotlib.patches as pa
import numpy as np

# 巻数 N のコイルの全部の巻きを同じ磁束 Φ が貫く → 鎖交磁束 NΦ
fig, ax = plot(5.0, 3.2)
ax.set_aspect("equal")
ax.axis("off")

# コイルの巻き: 縦長の楕円を横に並べる
xs = np.linspace(0, 3, 6)
for x in xs:
    ax.add_patch(pa.Ellipse((x, 0), 0.45, 1.6, fill=False, edgecolor="black", lw=1.6))

# 磁束の矢印: 全部の巻きを貫く太い矢印
ax.annotate("", xy=(4.1, 0), xytext=(-1.1, 0),
            arrowprops=dict(arrowstyle="-|>", lw=3, color="black", mutation_scale=22))
ax.text(4.25, 0, "$\\Phi$", ha="left", va="center", fontsize=16)

# 電流の引き出し線
ax.plot([0, 0, -0.6], [-0.8, -1.2, -1.2], color="black", lw=1.6)
ax.plot([3, 3, 3.6], [-0.8, -1.2, -1.2], color="black", lw=1.6)
ax.annotate("", xy=(-0.25, -1.2), xytext=(-0.6, -1.2),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="black"))
ax.text(-0.7, -1.2, "$I$", ha="right", va="center", fontsize=15)

ax.text(1.5, 1.05, "$N$ 巻きすべてを $\\Phi$ が貫く", ha="center", va="bottom", fontsize=13)
ax.text(1.5, -1.55, "鎖交磁束 $= N\\Phi$", ha="center", va="top", fontsize=14)

ax.set_xlim(-1.4, 4.8)
ax.set_ylim(-2.1, 1.6)
save(fig)
