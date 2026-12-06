from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 4.0)
ax.axis("off")

# 軸
ax.annotate("", xy=(4.2, 0), xytext=(-5.4, 0),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.annotate("", xy=(0, 3.4), xytext=(0, -3.4),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(4.2, -0.5, "$V$", fontsize=14, ha="right")
ax.text(0.15, 3.2, "$I$", fontsize=14)

# 順方向: 立ち上がりで急増
v = np.linspace(0, 1.6, 200)
i = 0.02 * (np.exp(v * 3.2) - 1)
m = i <= 3.0
ax.plot(v[m], i[m], color="black", lw=2.2)

# 逆方向: ほぼ 0、降伏電圧で急降下
ax.plot([-3.6, 0], [-0.08, 0], color="black", lw=2.2)
ax.plot([-3.6, -3.9], [-0.08, -3.0], color="black", lw=2.2)

# 領域ラベル
ax.text(1.0, 2.0, "順方向\nLED・レーザ", fontsize=12, ha="left", va="center")
ax.fill_between([-3.3, -0.2], -0.3, 0.3, color="0.85", zorder=0)
ax.text(-1.75, 1.0, "逆方向\n可変容量", fontsize=12, ha="center", va="center")
ax.text(-3.4, -2.0, "降伏\n定電圧", fontsize=12, ha="left", va="center")

ax.set_xlim(-5.6, 4.4)
ax.set_ylim(-3.6, 3.6)
save(fig)
