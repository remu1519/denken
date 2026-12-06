from figlib import plot, save
from matplotlib.patches import FancyBboxPatch, Circle

fig, ax = plot(5.6, 3.0)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.3, 0.6), 9.4, 2.6, boxstyle="round,pad=0,rounding_size=0.8",
                            fill=False, lw=1.6, color="black"))
ax.plot([0.9, 0.9], [1.2, 2.6], color="black", lw=5)
ax.plot([9.1, 9.1], [1.2, 2.6], color="black", lw=5)
ax.text(0.9, 0.15, "陰極 $-$", ha="center", fontsize=13)
ax.text(9.1, 0.15, "陽極 $+$", ha="center", fontsize=13)
arr = dict(arrowstyle="->", color="black", lw=1.6)
ax.annotate("", xy=(4.3, 2.5), xytext=(1.2, 2.5), arrowprops=arr)
ax.text(2.7, 2.7, "電子", ha="center", fontsize=12)
ax.add_patch(Circle((4.9, 2.5), 0.38, fill=False, lw=1.4, color="black"))
ax.text(4.9, 2.5, "Ar", ha="center", va="center", fontsize=11)
ax.text(5.5, 2.75, "電離", fontsize=12)
ax.annotate("", xy=(1.2, 1.6), xytext=(4.3, 1.6),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.6, ls="--"))
ax.text(2.7, 1.75, "正イオン", ha="center", fontsize=12)
ax.text(1.4, 0.95, "陰極をたたき電子を出す", ha="left", fontsize=10.5)
ax.add_patch(Circle((7.1, 1.6), 0.38, fill=True, lw=1.4, fc="0.8", ec="black"))
ax.text(7.1, 1.6, "Hg", ha="center", va="center", fontsize=11)
ax.annotate("", xy=(7.1, 3.55), xytext=(7.1, 2.0),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.4, ls=":"))
ax.text(7.3, 3.4, "紫外線", fontsize=12)
ax.annotate("", xy=(6.7, 1.6), xytext=(5.6, 1.6), arrowprops=arr)
ax.text(5.5, 1.05, "電子", fontsize=11)
ax.set_xlim(0, 10)
ax.set_ylim(0, 3.9)
ax.set_aspect("equal")
save(fig)
