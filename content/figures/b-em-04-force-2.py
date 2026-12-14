from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 3.8)
ax.set_aspect("equal")
ax.axis("off")

A, B = (-1.4, 0.0), (1.4, 0.0)

# A がつくる磁界（反時計回りの円の一部）
r = 2.8
ax.add_patch(mp.Arc(A, 2 * r, 2 * r, theta1=-5, theta2=35, ec="black", lw=1.1, ls="--"))
ax.annotate("", xy=(A[0] + r * 0.97, 0.75), xytext=(A[0] + r * 0.995, 0.3),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.1, mutation_scale=14))
ax.text(B[0] + 0.35, 1.45, "A がつくる磁界\nB の位置で上向き", fontsize=11, va="center")

for (x, y), name in ((A, "A"), (B, "B")):
    ax.add_patch(mp.Circle((x, y), 0.3, fc="white", ec="black", lw=1.8, zorder=3))
    ax.add_patch(mp.Circle((x, y), 0.08, fc="black", zorder=4))
    ax.text(x, y - 0.65, name, ha="center", va="center", fontsize=15)

# 引き合う力
ax.annotate("", xy=(0.4, 0), xytext=(B[0] - 0.35, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.0, mutation_scale=20), zorder=5)
ax.annotate("", xy=(-0.4, 0), xytext=(A[0] + 0.35, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.0, mutation_scale=20), zorder=5)
ax.text(0, -1.5, "どちらも電流は紙面の手前へ\n互いに引き合う", ha="center", va="center", fontsize=12)

ax.set_xlim(-2.3, 3.8)
ax.set_ylim(-2.1, 2.2)
save(fig)
