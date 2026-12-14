from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.0, 4.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-2.5, 2.5)

qp, qm = np.array([-1.5, 0.0]), np.array([1.5, 0.0])
R = 0.38


def field(p):
    e = np.zeros(2)
    for q, s in ((qp, 1), (qm, -1)):
        d = p - q
        e += s * d / np.linalg.norm(d) ** 3
    return e


for k in range(12):
    th = 2 * np.pi * k / 12 + np.pi / 12
    p = qp + R * np.array([np.cos(th), np.sin(th)])
    pts = [p.copy()]
    for _ in range(4000):
        e = field(p)
        p = p + 0.01 * e / np.linalg.norm(e)
        pts.append(p.copy())
        if np.linalg.norm(p - qm) < R or abs(p[0]) > 3.6 or abs(p[1]) > 2.5:
            break
    pts = np.array(pts)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    reached = np.linalg.norm(pts[-1] - qm) < R + 0.05
    lines = [(pts, s, False)]
    if not reached:
        # 枠の外へ出た線は、左右対称に負電荷側にも描く。向きは負電荷へ入る向き
        lines.append((pts * np.array([-1, 1]), s, True))
    for P, S, rev in lines:
        ax.plot(P[:, 0], P[:, 1], color="black", lw=1.2)
        i = min(np.searchsorted(S, S[-1] * 0.45 if reached else 0.9), len(P) - 2)
        a, b = (P[i + 1], P[i]) if rev else (P[i], P[i + 1])
        ax.add_patch(mp.FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, color="black", lw=0))

for q, sign in ((qp, "+"), (qm, "−")):
    ax.add_patch(mp.Circle(q, R, facecolor="white", edgecolor="black", lw=1.8, zorder=3))
    ax.text(q[0], q[1] - 0.02, sign, ha="center", va="center", fontsize=20, zorder=4)
save(fig)
