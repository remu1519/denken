from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 3.8)
ax.axis("off")
# 陽極板 (上) と 陰極板 (下)
ax.add_patch(Rectangle((0, 3.0), 4.0, 0.2, color="0.6"))
ax.add_patch(Rectangle((0, -0.2), 4.0, 0.2, color="0.6"))
ax.text(4.1, 3.1, "陽極板\n$V$ [V]", ha="left", va="center", fontsize=13)
ax.text(4.1, -0.1, "陰極板\n0 V", ha="left", va="center", fontsize=13)
# 電界 (陽極→陰極, 下向き)
for x in (0.4, 3.55, 3.85):
    ax.annotate("", xy=(x, 0.1), xytext=(x, 2.9),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2, ls="--"))
ax.text(3.45, 1.5, "電界\n$E = V/d$", ha="right", va="center", fontsize=12)
# 電子と力 (上向き)
ax.plot(1.1, 0.15, "o", color="black", ms=10)
ax.text(1.1, -0.45, "電子 $-e$", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(1.1, 1.8), xytext=(1.1, 0.3),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.5))
ax.text(1.25, 1.1, "$F = eE$", ha="left", va="center", fontsize=13)
# 間隔 d
ax.annotate("", xy=(-0.3, 3.0), xytext=(-0.3, 0.0),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.text(-0.4, 1.5, "$d$", ha="right", va="center", fontsize=14)
ax.set_xlim(-0.9, 5.2)
ax.set_ylim(-1.0, 3.5)
save(fig)
