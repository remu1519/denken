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


def trace(a, step=0.01, n=4000):
    p = np.array([0.06 * np.cos(a), h + 0.06 * np.sin(a)])
    pts = [p]
    for _ in range(n):
        e = field(p)
        p = p + step * e / np.linalg.norm(e)
        pts.append(p)
        if np.linalg.norm(p - np.array([0, -h])) < 0.06 or abs(p[0]) > 3.2 or abs(p[1]) > 3.0:
            break
    return np.array(pts)


fig, ax = plot(5.0, 4.6)
for k in range(12):
    a = np.pi / 2 + (k + 0.5) * 2 * np.pi / 12
    pts = trace(a)
    up = pts[:, 1] >= 0
    ax.plot(pts[up, 0], pts[up, 1], color="black", lw=1.3)
    ax.plot(pts[~up, 0], pts[~up, 1], color="0.55", lw=1.1, ls="--")
ax.plot([-3.2, 3.2], [0, 0], color="black", lw=2.5)
ax.plot(0, h, "o", color="black", ms=8)
ax.plot(0, -h, "o", mfc="white", mec="black", ms=8)
ax.text(0.3, h + 0.05, "$+Q$", fontsize=16, bbox=dict(fc="white", ec="none", pad=1))
ax.text(0.3, -h - 0.45, "$-Q$ 鏡像", fontsize=15, bbox=dict(fc="white", ec="none", pad=1))
ax.text(3.1, 0.12, "床 電位 0", fontsize=13, ha="right", bbox=dict(fc="white", ec="none", pad=1))
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-1.9, 3.0)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
