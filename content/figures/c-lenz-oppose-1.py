from figlib import plot, save
from matplotlib.patches import Ellipse, Rectangle

fig, ax = plot(5.0, 4.2)
# magnet above, moving down
ax.add_patch(Rectangle((-0.35, 1.6), 0.7, 0.6, fc="0.85", ec="black", lw=1.5))
ax.add_patch(Rectangle((-0.35, 2.2), 0.7, 0.6, fc="white", ec="black", lw=1.5))
ax.text(0, 1.9, "N", ha="center", va="center", fontsize=15)
ax.text(0, 2.5, "S", ha="center", va="center", fontsize=15)
ax.annotate("", xy=(-0.75, 1.5), xytext=(-0.75, 2.6),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.text(-0.85, 2.05, "近づける", ha="right", va="center", fontsize=12)
# coil
ax.add_patch(Ellipse((0, 0), 2.4, 0.7, fill=False, ec="black", lw=2.4))
# magnet flux (down, increasing) dashed
ax.annotate("", xy=(0.55, -0.9), xytext=(0.55, 1.4),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, ls="--"))
ax.text(0.7, 1.0, "磁石の磁束\n下向きに増える", fontsize=12, va="center")
# induced flux up, bold
ax.annotate("", xy=(-0.4, 1.2), xytext=(-0.4, -1.0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.6))
ax.text(-1.85, -1.2, "誘導電流の磁束は上向き", fontsize=12)
ax.text(1.3, -0.15, "コイル", fontsize=12, va="center")
ax.set_xlim(-2.0, 2.4)
ax.set_ylim(-1.5, 3.0)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
