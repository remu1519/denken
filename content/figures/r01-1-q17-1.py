from figlib import plot, save
import matplotlib.patches as patches

fig, ax = plot(5.2, 3.4)
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.4)

rows = [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 0)]
xs = [1.0, 2.6, 4.2]
ax.text(xs[0], 5.6, "$A$", ha="center", fontsize=16)
ax.text(xs[1], 5.6, "$B$", ha="center", fontsize=16)
ax.text(xs[2], 5.6, "出力", ha="center", fontsize=14)
ax.plot([0.3, 5.0], [5.2, 5.2], color="black", lw=1.2)
ys = [4.3, 3.2, 2.1, 1.0]
for (a, b, y), yy in zip(rows, ys):
    for x, v in zip(xs, (a, b, y)):
        ax.text(x, yy, str(v), ha="center", va="center", fontsize=16)

# (ロ) B=0 の行
ax.add_patch(patches.Rectangle((0.3, ys[1] - 0.42), 4.7, ys[0] - ys[1] + 0.84, fill=True,
                               facecolor="0.88", edgecolor="none", zorder=0))
ax.text(5.4, 4.0, "(ロ) $B$=0 の行", fontsize=13, va="center")
ax.text(5.4, 3.3, "→ 出力はいつも 1", fontsize=13, va="center")

# (ハ) B=1 の行
ax.add_patch(patches.Rectangle((0.3, ys[3] - 0.42), 4.7, ys[2] - ys[3] + 0.84, fill=False,
                               edgecolor="black", lw=1.6, ls="--", zorder=0))
ax.text(5.4, 1.9, "(ハ) $B$=1 の行", fontsize=13, va="center")
ax.text(5.4, 1.2, "→ 出力は $A$ の反対", fontsize=13, va="center")
save(fig)
