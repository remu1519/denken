from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(8.4, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 15.8)
ax.set_ylim(-0.7, 5.6)

R = 0.42  # 原子の半径
S = 2.0   # 原子の間隔


def panel(x0, center_label, title, mark):
    # 3x3 の原子。中央が不純物
    for i in range(3):
        for j in range(3):
            x, y = x0 + i * S, j * S
            # 右と上へ結合。結合ごとに電子2個
            if i < 2:
                ax.plot([x + R, x + S - R], [y, y], color="black", lw=1.2)
                for dy in (0.16, -0.16):
                    if mark == "hole" and i == 1 and j == 1 and dy < 0:
                        ax.add_patch(mp.Circle((x + S / 2, y + dy), 0.13, fill=False,
                                               color="black", lw=1.4))
                    else:
                        ax.add_patch(mp.Circle((x + S / 2, y + dy), 0.09, color="black"))
            if j < 2:
                ax.plot([x, x], [y + R, y + S - R], color="black", lw=1.2)
                for dx in (0.16, -0.16):
                    ax.add_patch(mp.Circle((x + dx, y + S / 2), 0.09, color="black"))
            center = (i == 1 and j == 1)
            ax.add_patch(mp.Circle((x, y), R, fill=False, color="black",
                                   lw=2.4 if center else 1.4))
            ax.text(x, y, center_label if center else "Si", ha="center", va="center",
                    fontsize=12)
    cx, cy = x0 + S, S
    arrow = dict(arrowstyle="-|>", color="black", lw=1.2)
    tx, ty = x0 + 2 * S + 0.8, cy - 1.3
    if mark == "electron":
        ex, ey = cx + 0.6, cy - 0.6
        ax.add_patch(mp.Circle((ex, ey), 0.13, color="black"))
        ax.annotate("余った\n電子", xy=(ex + 0.15, ey - 0.1), xytext=(tx, ty),
                    ha="left", va="center", fontsize=12, arrowprops=arrow)
    else:
        hx, hy = cx + S / 2, cy - 0.16
        ax.annotate("電子の\n空席\n=正孔", xy=(hx + 0.12, hy - 0.1), xytext=(tx, ty),
                    ha="left", va="center", fontsize=12, arrowprops=arrow)
    ax.text(x0 + S, 2 * S + 0.8, title, ha="center", va="bottom", fontsize=14)


panel(0, "P", "n形 リン5価を混ぜる", "electron")
panel(8.8, "B", "p形 ホウ素3価を混ぜる", "hole")
save(fig)
