from figlib import plot, save
from matplotlib.patches import Rectangle

# 幅 = 容量、高さ = 電圧、面積 = 電荷
fig, ax = plot(5.6, 3.4)
# つなぐ前: C に V、2C は空
ax.add_patch(Rectangle((0, 0), 1, 1, facecolor="0.75", edgecolor="black", lw=1.4))
ax.plot([1.3, 3.3], [0, 0], color="black", lw=2.5)
ax.text(0.5, 0.5, "$CV$", ha="center", va="center", fontsize=12)
ax.text(0.5, -0.06, "$C$", ha="center", va="top", fontsize=12)
ax.text(2.3, -0.06, "$2C$", ha="center", va="top", fontsize=12)
ax.text(2.3, 0.2, "空", ha="center", va="center", fontsize=12)
ax.text(1.65, 1.12, "つなぐ前", ha="center", fontsize=13)
# 矢印
ax.annotate("", xy=(4.0, 0.5), xytext=(3.5, 0.5),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.6))
# つないだ後: 3C に V/3
ax.add_patch(Rectangle((4.2, 0), 3, 1 / 3, facecolor="0.75", edgecolor="black", lw=1.4))
ax.text(5.7, 1 / 6, "$CV$", ha="center", va="center", fontsize=12)
ax.text(5.7, -0.06, "$3C$", ha="center", va="top", fontsize=12)
ax.text(5.7, 1.12, "つないだ後", ha="center", fontsize=13)
ax.plot([4.2, 7.2], [1, 1], color="black", ls=":", lw=1.2)
ax.text(7.3, 1 / 3, "$V/3$", va="center", fontsize=12)
ax.set_xlim(-0.3, 8.1)
ax.set_ylim(-0.25, 1.3)
ax.set_xticks([])
ax.set_yticks([1])
ax.set_yticklabels(["$V$"])
ax.set_ylabel("電圧")
ax.set_title("幅が容量、面積が電荷", fontsize=13)
save(fig)
