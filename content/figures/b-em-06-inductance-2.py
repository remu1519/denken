from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 4.4)
ax.set_aspect("equal")
ax.axis("off")

def coils(y, x0):
    for x in (x0, x0 + 0.4, x0 + 0.8):
        ax.add_patch(mp.Ellipse((x, y), 0.4, 1.3, fc="none", ec="black", lw=1.5))

def arrow(x1, x2, y, ls="-"):
    ax.annotate("", xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6, ls=ls, mutation_scale=16))

for y, title, opp, res in ((1.6, "和動", False, "$L_1+L_2+2M$"),
                           (-1.6, "差動", True, "$L_1+L_2-2M$")):
    ax.text(-3.6, y, title, fontsize=15, va="center", ha="center")
    coils(y, -2.4)
    coils(y, 0.4)
    ax.text(-2.0, y + 0.95, "$L_1$", ha="center", fontsize=14)
    ax.text(0.8, y + 0.95, "$L_2$", ha="center", fontsize=14)
    arrow(-2.8, -1.2, y - 0.05)
    if opp:
        arrow(1.6, 0.0, y - 0.05, ls="--")
    else:
        arrow(0.0, 1.6, y - 0.05, ls="--")
    ax.text(2.1, y + 0.25, "磁束が" + ("逆向き" if opp else "同じ向き"), fontsize=12, va="center")
    ax.text(2.1, y - 0.35, "合成 " + res, fontsize=13, va="center")

ax.set_xlim(-4.1, 5.3)
ax.set_ylim(-2.6, 2.8)
save(fig)
