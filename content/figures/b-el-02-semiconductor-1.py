from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(7.6, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 13.6)
ax.set_ylim(-1.7, 5.6)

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
                    if not (mark == "hole" and i == 0 and j == 1 and dy < 0):
                        ax.add_patch(mp.Circle((x + S / 2, y + dy), 0.09, color="black"))
                    else:
                        ax.add_patch(mp.Circle((x + S / 2, y + dy), 0.13, fill=False,
                                               color="black", lw=1.4))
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
    if mark == "electron":
        ex, ey = cx + 0.75, cy + 0.75
        ax.add_patch(mp.Circle((ex, ey), 0.13, color="black"))
        ax.text(ex + 0.25, ey + 0.2, "余った電子", ha="left", va="bottom", fontsize=12)
    else:
        hx = x0 + S / 2
        ax.annotate("電子の空席\n＝正孔", xy=(hx, cy - 0.3), xytext=(hx - 0.2, cy - 1.15),
                    ha="center", va="top", fontsize=12,
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2))
    ax.text(x0 + S, 2 * S + 0.8, title, ha="center", va="bottom", fontsize=14)


panel(0, "P", "n形 リン5価を混ぜる", "electron")
panel(8, "B", "p形 ホウ素3価を混ぜる", "hole")
save(fig)
