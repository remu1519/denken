from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.4, 4.2)


def stack(x0, gaps, er, title, side="left"):
    w = 1.8
    y = 10.0
    ax.text(x0 + w / 2, 11.4, title, ha="center", fontsize=14)
    for g in gaps:
        top, bot = y, y - g
        ax.add_patch(Rectangle((x0, bot), w, g, color="0.85", zorder=0))
        ax.plot([x0 - 0.1, x0 + w + 0.1], [top, top], color="black", lw=3)
        ax.plot([x0 - 0.1, x0 + w + 0.1], [bot, bot], color="black", lw=3)
        if side == "left":
            ax.text(x0 - 0.25, (top + bot) / 2, f"{g} mm", ha="right", va="center", fontsize=12)
        else:
            ax.text(x0 + w + 0.25, (top + bot) / 2, f"{g} mm", ha="left", va="center", fontsize=12)
        # 1 mm ごとに同じ長さの矢印 = 同じ電界
        for k in range(g):
            yy = top - k - 0.15
            for xx in (x0 + 0.5, x0 + 1.3):
                ax.annotate("", xy=(xx, yy - 0.7), xytext=(xx, yy),
                            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.1,
                                            mutation_scale=8, shrinkA=0, shrinkB=0))
        y = bot
    ax.text(x0 + w / 2, -0.9, f"$\\varepsilon_r$ = {er}", ha="center", fontsize=13)


stack(0.0, [2, 3, 5], 3, "$E_A$ の列")
stack(3.2, [4, 6], 2, "$E_B$ の列", side="right")
ax.text(2.5, 5.0, "矢印は\nどこも\n同じ長さ", ha="center", va="center", fontsize=11)
ax.text(2.5, -2.2, "どちらも 10 kV ÷ 10 mm = 1 kV/mm", ha="center", fontsize=13)
ax.set_xlim(-1.4, 6.4)
ax.set_ylim(-2.8, 12.2)
ax.axis("off")
save(fig)
