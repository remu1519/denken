from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.0, 5.0)
ax.set_aspect("equal")
ax.axis("off")

lw = 1.6
R = 1.6
A = np.array([0.0, R])
B = np.array([R * np.cos(np.deg2rad(-30)), R * np.sin(np.deg2rad(-30))])
C = np.array([-B[0], B[1]])


def side(p, q):
    """p-q の辺の真ん中に負荷の箱を置く"""
    d = q - p
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    h, w = 0.42, 0.16
    ax.plot(*zip(p, m - u * h), color="black", lw=lw)
    ax.plot(*zip(m + u * h, q), color="black", lw=lw)
    pts = [m - u * h - n * w, m + u * h - n * w, m + u * h + n * w, m - u * h + n * w]
    ax.add_patch(mp.Polygon(pts, closed=True, fill=False, color="black", lw=lw))
    return m, u, n


arrow = dict(arrowstyle="-|>", mutation_scale=16, lw=1.4, color="black")

mab, uab, nab = side(A, B)
side(B, C)
mca, uca, nca = side(C, A)

# 線を外へ
out = {}
for P, name, dirv in [(A, "a", np.array([0, 1])), (B, "b", B / R), (C, "c", C / R)]:
    E = P + dirv * 1.3
    ax.plot(*zip(P, E), color="black", lw=lw)
    ax.plot(*P, "o", color="black", ms=5)
    out[name] = (P, E, dirv)
    ax.text(*(E + dirv * 0.15), name, ha="center", va="center", fontsize=15)

# 線電流 Ia: 線 a を下向き(頂点 a に流れ込む)
P, E, dv = out["a"]
ax.add_patch(mp.FancyArrowPatch(tuple(E - np.array([0.22, 0.1])), tuple(P + np.array([-0.22, 0.25])), **arrow))
ax.text(-0.3, A[1] + 0.75, "線電流 $I_a$", ha="right", va="center", fontsize=13)

# 相電流 Iab: 辺 ab を a から b へ、外側に
s = mab + nab * 0.42
ax.add_patch(mp.FancyArrowPatch(tuple(s - uab * 0.45), tuple(s + uab * 0.45), **arrow))
ax.text(*(mab + nab * 0.8), "相電流\n$I_{ab}$", ha="left", va="center", fontsize=13)

# 相電流 Ica: 辺 ca を c から a へ、外側に
s = mca + nca * 0.42
ax.add_patch(mp.FancyArrowPatch(tuple(s - uca * 0.45), tuple(s + uca * 0.45), **arrow))
ax.text(*(mca + nca * 0.85), "相電流\n$I_{ca}$", ha="right", va="center", fontsize=13)

# 線間電圧 = 相電圧 の注記(辺 bc の下)
ax.text(0, B[1] - 0.45, "負荷の両端 = 線と線の間", ha="center", va="top", fontsize=12)

ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-2.3, 3.4)
save(fig)
