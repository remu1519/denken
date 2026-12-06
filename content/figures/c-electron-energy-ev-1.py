from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 3.4)
ax.add_patch(Rectangle((0, 0), 1, 2, facecolor="0.75", edgecolor="black", lw=1.5))
ax.add_patch(Rectangle((0, 0), 2, 1, facecolor="none", edgecolor="black", lw=1.5, ls="--", hatch="//"))
ax.text(0.5, 1.5, "間隔 $d$", ha="center", va="center", fontsize=12)
ax.text(1.5, 0.5, "間隔 $2d$", ha="center", va="center", fontsize=12,
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(1.15, 1.75, "どちらも面積 $= eV$", ha="left", va="center", fontsize=13)
ax.set_xticks([1, 2])
ax.set_xticklabels(["$d$", "$2d$"], fontsize=13)
ax.set_yticks([1, 2])
ax.set_yticklabels(["$\\frac{eV}{2d}$", "$\\frac{eV}{d}$"], fontsize=14)
ax.set_xlabel("進んだ距離", fontsize=12)
ax.set_ylabel("電子が受ける力", fontsize=12)
ax.set_xlim(0, 2.8)
ax.set_ylim(0, 2.4)
save(fig)
