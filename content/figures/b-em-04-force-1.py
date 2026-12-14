from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 3.8)
ax.set_aspect("equal")
ax.axis("off")

# 磁極
for x, name in ((-3.0, "N"), (2.0, "S")):
    ax.add_patch(mp.Rectangle((x, -1.3), 1.0, 2.6, fc="white", ec="black", lw=1.6))
    ax.text(x + 0.5, 0, name, ha="center", va="center", fontsize=20)

# 磁力線（右向き）
for y in (-0.9, -0.3, 0.3, 0.9):
    ax.annotate("", xy=(1.95, y), xytext=(-1.95, y),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=0.9, mutation_scale=12))
ax.text(-2.9, -1.7, "磁界 $B$ は右向き", fontsize=12, va="center")

# 電線（手前向き：丸に点）
ax.add_patch(mp.Circle((0, 0), 0.3, fc="white", ec="black", lw=1.8, zorder=3))
ax.add_patch(mp.Circle((0, 0), 0.08, fc="black", zorder=4))

# 力（上向き）
ax.annotate("", xy=(0, 2.0), xytext=(0, 0.35),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=22), zorder=5)
ax.text(0.25, 1.75, "力 $F$", fontsize=14, va="center")

ax.annotate("電流 $I$ は紙面の手前へ", xy=(0.22, -0.22), xytext=(0.4, -2.3),
            fontsize=12, va="center",
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))

ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-2.6, 2.2)
save(fig)
