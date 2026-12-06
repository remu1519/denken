from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

fig, ax = plot(5.2, 3.4)
ax.set_aspect("equal")
ax.axis("off")

xa, xb = -1.5, 1.5


def wire(x, name):
    ax.add_patch(Circle((x, 0), 0.22, fill=False, lw=1.6, color="black"))
    r = 0.22 / np.sqrt(2)
    ax.plot([x - r, x + r], [-r, r], color="black", lw=1.4)
    ax.plot([x - r, x + r], [r, -r], color="black", lw=1.4)
    ax.text(x, -0.5, name, ha="center", va="top", fontsize=13,
            bbox=dict(fc="white", ec="none", pad=1), zorder=5)


# A の磁界: 紙面に入る電流なので時計回り
R = 3.0
th = np.linspace(np.radians(25), np.radians(-25), 50)
ax.plot(xa + R * np.cos(th), R * np.sin(th), color="black", lw=1.0, ls="--")
th2 = np.linspace(np.radians(155), np.radians(205), 50)
ax.plot(xb + R * np.cos(th2), R * np.sin(th2), color="black", lw=1.0, ls="--")

wire(xa, "導体A")
wire(xb, "導体B")


def arrow(p, q, lw=1.6):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16,
                                 color="black", lw=lw))


# B の位置での A の磁界は -z
arrow((xb + 0.45, 0.55), (xb + 0.45, -0.55))
ax.text(xb + 0.6, 0.05, "Aの磁界\n$-z$", fontsize=11, va="center")
# A の位置での B の磁界は +z
arrow((xa - 0.45, -0.55), (xa - 0.45, 0.55))
ax.text(xa - 0.6, 0.05, "Bの磁界\n$+z$", fontsize=11, va="center", ha="right")

# 力
arrow((xa + 0.3, 0), (xa + 1.2, 0), lw=2.6)
arrow((xb - 0.3, 0), (xb - 1.2, 0), lw=2.6)
ax.text(xa + 0.75, 0.15, "$+x$", ha="center", va="bottom", fontsize=12)
ax.text(xb - 0.75, 0.15, "$-x$", ha="center", va="bottom", fontsize=12)

ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-1.3, 1.3)
save(fig)
