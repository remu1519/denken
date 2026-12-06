from figlib import plot, save
import matplotlib.patches as patches

fig, ax = plot(5.2, 3.4)
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.4)

rows = [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 0)]
xs = [1.0, 2.6, 4.2]
ax.text(xs[0], 5.6, "入力", ha="center", fontsize=14)
ax.text(xs[1], 5.6, "固定側", ha="center", fontsize=14)
ax.text(xs[2], 5.6, "出力", ha="center", fontsize=14)
ax.plot([0.2, 5.0], [5.2, 5.2], color="black", lw=1.2)
ys = [4.3, 3.2, 2.1, 1.0]
for (a, b, y), yy in zip(rows, ys):
    for x, v in zip(xs, (a, b, y)):
        ax.text(x, yy, str(v), ha="center", va="center", fontsize=16)

ax.add_patch(patches.Rectangle((0.2, ys[1] - 0.42), 4.8, ys[0] - ys[1] + 0.84,
                               facecolor="0.88", edgecolor="none", zorder=0))
ax.text(5.4, 4.0, "(ロ) 「0」固定", fontsize=13, va="center")
ax.text(5.4, 3.3, "→ 出力は 1 のまま", fontsize=13, va="center")

ax.add_patch(patches.Rectangle((0.2, ys[3] - 0.42), 4.8, ys[2] - ys[3] + 0.84, fill=False,
                               edgecolor="black", lw=1.6, ls="--", zorder=0))
ax.text(5.4, 1.9, "(ハ) 「1」固定", fontsize=13, va="center")
ax.text(5.4, 1.2, "→ 入力の反対 = NOT", fontsize=13, va="center")
save(fig)
