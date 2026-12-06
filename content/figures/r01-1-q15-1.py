from figlib import plot, save
import numpy as np

h = 1.0


def field(p):
    x, y = p
    e = np.zeros(2)
    for q, yc in ((1, h), (-1, -h)):
        r = np.array([x, y - yc])
        e += q * r / np.linalg.norm(r) ** 3
    return e


def trace(a, step=0.01, n=3000):
    p = np.array([0.06 * np.cos(a), h + 0.06 * np.sin(a)])
    pts = [p]
    for _ in range(n):
        e = field(p)
        p = p + step * e / np.linalg.norm(e)
        pts.append(p)
        if p[1] <= 0 or abs(p[0]) > 3.2 or p[1] > 3.2:
            break
    return np.array(pts)


fig, ax = plot(5.0, 3.6)
for k in range(14):
    a = np.pi / 2 + (k + 0.5) * 2 * np.pi / 14
    pts = trace(a)
    ax.plot(pts[:, 0], pts[:, 1], color="black", lw=1.2)
    i = min(len(pts) // 2, 110)
    ax.annotate("", xy=pts[i + 1], xytext=pts[i - 1],
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2))
ax.plot([-3.2, 3.2], [0, 0], color="black", lw=2.5)
for x in np.arange(-3.1, 3.2, 0.25):
    ax.plot([x, x - 0.15], [0, -0.18], color="black", lw=1)
ax.plot(0, h, "o", color="black", ms=8)
ax.text(0.3, h + 0.05, "$+Q$", fontsize=16, bbox=dict(fc="white", ec="none", pad=1))
ax.text(0.3, -0.6, "接地した導体の床", fontsize=13)
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-0.8, 3.2)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
