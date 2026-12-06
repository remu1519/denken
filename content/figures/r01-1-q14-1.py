from figlib import plot, save
from matplotlib.patches import FancyBboxPatch

fig, ax = plot(5.6, 3.0)
ax.set_xlim(0, 10)
ax.set_ylim(0, 5.4)
ax.axis("off")


def box(x, y, w, text, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, 1.1, boxstyle="round,pad=0.08",
                                fc="0.88" if bold else "none", ec="black", lw=2.0 if bold else 1.3))
    ax.text(x + w / 2, y + 0.55, text, ha="center", va="center", fontsize=12)


def arrow(x1, x2, y):
    ax.annotate("", xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="->", lw=1.4, color="black"))


ax.text(0, 5.0, "整流形", fontsize=13, fontweight="bold", va="center")
ax.text(0.2, 3.85, "交流", fontsize=12, va="center")
arrow(1.1, 1.9, 3.85)
box(2.0, 3.3, 2.4, "整流器")
arrow(4.5, 5.6, 3.85)
box(5.7, 3.3, 3.9, "永久磁石可動コイル形", bold=True)

ax.text(0, 2.2, "熱電対形", fontsize=13, fontweight="bold", va="center")
ax.text(0.2, 1.05, "交流\n直流", fontsize=12, va="center", linespacing=1.1)
arrow(1.1, 1.9, 1.05)
box(2.0, 0.5, 2.4, "熱線＋熱電対")
arrow(4.5, 5.6, 1.05)
box(5.7, 0.5, 3.9, "永久磁石可動コイル形", bold=True)
save(fig)
