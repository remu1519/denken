from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 2.8)
ax.axis("off")
ax.set_xlim(0, 6)
ax.set_ylim(0, 4.2)

xs = [2.0, 2.8, 3.6]  # 一の位, 小数第1位, 小数第2位
rows = [
    ("", ["0", ".5", "1"], 3.3),
    ("+", ["2", ".2", "?"], 2.3),
    ("", ["2", ".7", "?"], 0.9),
]
for sign, digits, y in rows:
    if sign:
        ax.text(1.2, y, sign, fontsize=22, ha="center", va="center")
    for x, s in zip(xs, digits):
        ax.text(x, y, s, fontsize=24, ha="center", va="center")
ax.plot([1.0, 4.1], [1.6, 1.6], color="black", lw=1.6)
ax.add_patch(Rectangle((3.25, 0.4), 0.7, 3.4, facecolor="0.85", edgecolor="black", ls="--", lw=1.2))
ax.text(4.3, 2.3, "2.2 の小数第2位は\nわからない", fontsize=12, va="center")
ax.text(4.3, 0.9, "→ 答えも\n小数第1位まで", fontsize=12, va="center")
save(fig)
