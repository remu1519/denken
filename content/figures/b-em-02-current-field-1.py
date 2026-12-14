from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 4.2)
ax.set_aspect("equal")
ax.axis("off")

# 紙面を貫く電流（手前向き：丸に点）
ax.add_patch(mp.Circle((0, 0), 0.28, fc="white", ec="black", lw=1.8, zorder=3))
ax.add_patch(mp.Circle((0, 0), 0.07, fc="black", ec="black", zorder=4))
ax.annotate("電流 $I$ は\n紙面の手前へ", xy=(0.2, -0.2), xytext=(2.2, -1.3),
            fontsize=12, va="center",
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))

for r in (1.1, 1.9):
    ax.add_patch(mp.Circle((0, 0), r, fill=False, ec="black", lw=1.3))
    # 反時計回りの矢印
    for (x, y, dx, dy) in [(0, r, -0.15, 0), (0, -r, 0.15, 0), (-r, 0, 0, -0.15), (r, 0, 0, 0.15)]:
        ax.annotate("", xy=(x + dx, y + dy), xytext=(x - dx, y - dy),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))

ax.annotate("", xy=(1.9 * 0.707, 1.9 * 0.707), xytext=(0.2, 0.2),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.0))
ax.text(0.95, 0.55, "$r$", fontsize=15)
ax.text(2.2, 1.6, "磁界は\n反時計回り", fontsize=12, va="center")
ax.text(0.6, -2.6, "離れるほど弱い  $H=\\dfrac{I}{2\\pi r}$", ha="center", fontsize=13)
ax.set_xlim(-2.3, 3.6)
ax.set_ylim(-3.0, 2.2)
save(fig)
