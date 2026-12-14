from figlib import plot, save
from matplotlib.patches import Ellipse

fig, ax = plot(5.0, 3.8)
ax.set_axis_off()
ax.set_xlim(0, 10)
ax.set_ylim(0, 7.4)
ax.set_aspect("equal")

L, R = 2.0, 8.0
y0, y1 = 1.0, 6.6
ax.plot([L, L], [y0, y1], color="black", lw=4)
ax.plot([R, R], [y0, y1], color="black", lw=4)
for y in (1.6, 2.7, 3.8, 4.9, 6.0):
    ax.text(L + 0.35, y, "+", fontsize=16, ha="center", va="center")
    ax.text(R - 0.35, y, "−", fontsize=16, ha="center", va="center")
# 分極した分子: 正の板側に負の端、負の板側に正の端
for x in (3.6, 5.0, 6.4):
    for y in (1.6, 2.7, 3.8, 4.9, 6.0):
        ax.add_patch(Ellipse((x, y), 1.1, 0.75, fill=False, color="black", lw=1.2))
        ax.text(x - 0.27, y, "−", fontsize=12, ha="center", va="center")
        ax.text(x + 0.27, y, "+", fontsize=12, ha="center", va="center")
ax.text(5.0, 7.05, "誘電体の分子が向きをそろえる", fontsize=14, ha="center", va="center")
ax.text(5.0, 0.35, "板の電荷の一部を打ち消す", fontsize=14, ha="center", va="center")
save(fig)
