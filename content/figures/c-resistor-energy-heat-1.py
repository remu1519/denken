from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.add_patch(Rectangle((3.5, 1.5), 3, 7, fill=True, facecolor="0.9", edgecolor="black", lw=1.6))
ax.text(5, 9.2, "低電位", ha="center", fontsize=15)
ax.text(5, 0.5, "高電位", ha="center", fontsize=15)
ax.annotate("", xy=(2.2, 8), xytext=(2.2, 2), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="black"))
ax.text(2.0, 5, "電流 $I$\n電界 $E$", ha="right", va="center", fontsize=14)
ax.annotate("", xy=(7.8, 2), xytext=(7.8, 8), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="black", ls="--"))
ax.text(8.1, 5, "電子", ha="left", va="center", fontsize=14)
for y in (3, 5, 7):
    ax.plot(5, y, "o", color="black", ms=7)
ax.text(5.4, 5, "原子", ha="left", va="center", fontsize=12)
save(fig)
