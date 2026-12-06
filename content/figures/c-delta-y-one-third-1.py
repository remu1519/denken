from figlib import plot, save
import numpy as np

# Δ と Y を並べ、1 素子の電圧・電流と線電流を比べる
fig, ax = plot(6.4, 3.6)
ax.axis("off")


def tri(cx):
    a = np.deg2rad([90, 210, 330])
    return [(cx + np.cos(t), 0.2 + np.sin(t)) for t in a]


# Δ
p = tri(0)
for i in range(3):
    (x0, y0), (x1, y1) = p[i], p[(i + 1) % 3]
    ax.plot([x0, x1], [y0, y1], color="black", lw=2.4)
for x, y in p:
    ax.plot(x, y, "o", color="black", ms=6)
ax.text(0, -1.0, "Δ: 各辺 $Z$", ha="center", fontsize=13)
ax.text(0, -1.45, "電圧 $V$ → 電流 $V/Z$", ha="center", fontsize=13)
ax.text(0, -1.95, "線電流 $\\sqrt{3}\\,V/Z$", ha="center", fontsize=13)

# Y
q = tri(3.4)
c = (3.4, 0.2)
for x, y in q:
    ax.plot([c[0], x], [c[1], y], color="black", lw=2.4)
    ax.plot(x, y, "o", color="black", ms=6)
ax.text(3.4, -1.0, "Y: 各相 $Z/3$", ha="center", fontsize=13)
ax.text(3.4, -1.45, "電圧 $V/\\sqrt{3}$ → 電流 $\\sqrt{3}\\,V/Z$", ha="center", fontsize=13)
ax.text(3.4, -1.95, "線電流 $\\sqrt{3}\\,V/Z$", ha="center", fontsize=13)

ax.annotate("", xy=(2.1, 0.2), xytext=(1.3, 0.2),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.4))
ax.text(1.7, 0.35, "等価", ha="center", fontsize=12)
ax.set_xlim(-1.4, 4.9)
ax.set_ylim(-2.2, 1.35)
ax.set_aspect("equal")
save(fig)
