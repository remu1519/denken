from figlib import plot, save
from matplotlib.patches import Rectangle, FancyArrowPatch

fig, ax = plot(5.0, 3.0)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis("off")


def box(x, y, w, h, text):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=1.8, ec="black"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=15)


def arrow(p, q):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, lw=1.6, color="black"))


box(3.5, 3.6, 3, 1.6, "増幅器\n$A$ 倍")
box(3.5, 0.6, 3, 1.6, "帰還回路\n$\\beta$ 倍")
# 増幅器の出力から右へ、下へ、帰還回路へ
ax.plot([6.5, 8.5, 8.5], [4.4, 4.4, 1.4], color="black", lw=1.6)
arrow((8.5, 1.4), (6.5, 1.4))
# 帰還回路から左へ、上へ、増幅器の入力へ
ax.plot([3.5, 1.5, 1.5], [1.4, 1.4, 4.4], color="black", lw=1.6)
arrow((1.5, 4.4), (3.5, 4.4))
ax.text(8.7, 4.7, "出力 $v$", fontsize=14, ha="left")
ax.text(1.3, 4.7, "戻る $\\beta v$", fontsize=14, ha="center")
ax.text(5.0, 2.9, "一周で $A\\beta$ 倍", fontsize=14, ha="center")
save(fig)
