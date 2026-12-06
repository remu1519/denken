from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 3.6)
ax.axis("off")
ax.add_patch(Rectangle((0, 0), 0.25, 3, color="0.6"))
ax.add_patch(Rectangle((4.75, 0), 0.25, 3, color="0.6"))
ax.text(0.12, 3.25, "電極K\n$-2000$ V", ha="center", va="bottom", fontsize=13)
ax.text(4.88, 3.25, "電極P\n0 V", ha="center", va="bottom", fontsize=13)
for y in (0.5, 1.2, 2.6):
    ax.annotate("", xy=(0.4, y), xytext=(4.6, y),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2, ls="--"))
ax.text(2.5, 2.75, "電界 $E = V/d$", ha="center", va="bottom", fontsize=13)
ax.plot(0.75, 1.9, "o", color="black", ms=9)
ax.annotate("", xy=(2.3, 1.9), xytext=(0.95, 1.9),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.5))
ax.text(1.6, 2.05, "電子が受ける力 $eE$", ha="left", va="bottom", fontsize=12)
ax.annotate("", xy=(0.25, -0.35), xytext=(4.75, -0.35),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.text(2.5, -0.45, "$d$ = 6 mm", ha="center", va="top", fontsize=13)
ax.set_xlim(-0.2, 5.2)
ax.set_ylim(-1.0, 4.2)
save(fig)
