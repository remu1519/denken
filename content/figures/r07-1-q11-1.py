from figlib import save
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

fig, axes = plt.subplots(1, 2, figsize=(7.2, 4.6))
for ax, kind in zip(axes, ["p", "n"]):
    ax.add_patch(Rectangle((-1, -1.5), 2, 3, fill=False, lw=1.6, ec="black"))
    ax.add_patch(Rectangle((-1.12, -1.5), 0.12, 3, fc="0.6", ec="black", lw=1))
    ax.add_patch(Rectangle((1.0, -1.5), 0.12, 3, fc="0.6", ec="black", lw=1))
    ax.text(-1.1, -1.85, "電極①", ha="center", fontsize=12)
    ax.text(1.1, -1.85, "電極②", ha="center", fontsize=12)
    ax.add_patch(Circle((-0.3, 1.05), 0.15, fill=False, lw=1.3, ec="black"))
    ax.plot(-0.3, 1.05, "o", color="black", ms=3)
    ax.text(-0.08, 0.98, "$B$", fontsize=14)
    ax.annotate("", xy=(0, -2.2), xytext=(0, -1.55),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
    ax.annotate("", xy=(0, 1.5), xytext=(0, 2.15),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
    ax.text(0.12, 1.8, "$I$", fontsize=14)
    if kind == "p":
        sym, vdir, lab = "+", -1, "正孔"
        title = "p形: 正孔が①へ, ①が正"
        edge_l, edge_r = "+", "−"
    else:
        sym, vdir, lab = "−", 1, "電子"
        title = "n形: 電子が①へ, ①が負"
        edge_l, edge_r = "−", "+"
    ax.add_patch(Circle((0, 0), 0.2, fc="white", ec="black", lw=1.4))
    ax.text(0, -0.02, sym, ha="center", va="center", fontsize=15)
    ax.annotate("", xy=(0, 0.75 * vdir), xytext=(0, 0.22 * vdir),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.3))
    ax.text(0.12, 0.55 * vdir - 0.05, "$v$", fontsize=13)
    ax.annotate("", xy=(-0.7, 0), xytext=(-0.22, 0),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=3))
    ax.text(-0.45, 0.14, "力", fontsize=12, ha="center")
    ax.text(0.28, -0.03, lab, fontsize=12, va="center")
    for y in [-1.1, -0.5, 0.5, 1.1]:
        ax.text(-0.84, y, edge_l, ha="center", va="center", fontsize=14)
        ax.text(0.84, y, edge_r, ha="center", va="center", fontsize=14)
    ax.set_title(title, fontsize=12)
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-2.3, 2.2)
    ax.set_aspect("equal")
    ax.axis("off")
fig.text(0.5, 0.02, "上から見た図. ⊙ は上向きの磁界, 電流は奥から手前へ", ha="center", fontsize=11)
save(fig)
