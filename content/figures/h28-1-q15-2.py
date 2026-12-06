from figlib import plot, save
import numpy as np

# 電位の三角形: B' は a-c の中点、b との距離は √3/2 V
fig, ax = plot(4.2, 3.8)
a = np.array([0.0, 0.0])
c = np.array([1.0, 0.0])
b = np.array([0.5, np.sqrt(3) / 2])
m = (a + c) / 2
tri = np.array([a, c, b, a])
ax.plot(tri[:, 0], tri[:, 1], color="black", lw=1.4)
ax.plot([b[0], m[0]], [b[1], m[1]], color="black", lw=2.6)
ax.plot(*m, "o", color="black", ms=7)
for p, s, dx, dy in [(a, "a", -0.07, -0.05), (c, "c", 0.04, -0.05), (b, "b", -0.02, 0.05), (m, "B'", -0.04, -0.11)]:
    ax.text(p[0] + dx, p[1] + dy, s, fontsize=15)
ax.text(0.54, 0.16, "$\\frac{\\sqrt{3}}{2}V$", fontsize=17)
ax.text(0.08, 0.47, "$V$", fontsize=15)
ax.text(0.2, -0.12, "$V/2$", fontsize=13)
ax.text(0.68, -0.12, "$V/2$", fontsize=13)
ax.set_aspect("equal")
ax.set_xlim(-0.15, 1.15)
ax.set_ylim(-0.2, 1.0)
ax.axis("off")
save(fig)
