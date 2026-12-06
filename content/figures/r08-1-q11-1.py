from figlib import plot, save
import matplotlib.pyplot as plt

fig, ax = plot(6.0, 4.6)
ax.set_aspect("equal")
ax.axis("off")

pos = [(x, y) for y in (0, 1, 2) for x in (0, 1, 2)]
center = (1, 1)

# 結合の線と、結合ごとの電子2個
for (x, y) in pos:
    for dx, dy in ((1, 0), (0, 1)):
        nx, ny = x + dx, y + dy
        if (nx, ny) not in pos:
            continue
        ax.plot([x, nx], [y, ny], color="black", lw=1.2, zorder=1)
        mx, my = (x + nx) / 2, (y + ny) / 2
        off = 0.07
        pts = [(mx - off * dy, my - off * dx), (mx + off * dy, my + off * dx)]
        missing = (x, y) == center and (dx, dy) == (1, 0)
        for i, (px, py) in enumerate(pts):
            if missing and i == 1:
                ax.add_patch(plt.Circle((px, py), 0.06, fc="white", ec="black", lw=1.6, zorder=3))
            else:
                ax.add_patch(plt.Circle((px, py), 0.045, color="black", zorder=3))

for (x, y) in pos:
    is_b = (x, y) == center
    ax.add_patch(plt.Circle((x, y), 0.22, fc="0.75" if is_b else "white",
                            ec="black", lw=2.4 if is_b else 1.4, zorder=2))
    ax.text(x, y, "B" if is_b else "Si", ha="center", va="center", fontsize=15, zorder=4)

ax.annotate("正孔\n電子が1個足りない", xy=(1.5, 1.07), xytext=(2.4, 1.45),
            ha="left", va="bottom", fontsize=12,
            bbox=dict(fc="white", ec="none", pad=1),
            arrowprops=dict(arrowstyle="->", color="black"), zorder=5)
ax.set_xlim(-0.4, 3.9)
ax.set_ylim(-0.4, 2.4)
save(fig)
