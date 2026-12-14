from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(7.6, 4.0)
ax.set_aspect("equal")
ax.axis("off")

lw = 1.6


def box(p, q, label, side=1, off=0.55):
    """p-q の線の真ん中にインピーダンスの箱を置き、外側に label を書く"""
    p, q = np.array(p), np.array(q)
    d = q - p
    u = d / np.linalg.norm(d)
    n = np.array([-u[1], u[0]]) * side
    m = (p + q) / 2
    h, w = 0.38, 0.15
    ax.plot(*zip(p, m - u * h), color="black", lw=lw)
    ax.plot(*zip(m + u * h, q), color="black", lw=lw)
    pts = [m - u * h - n * w, m + u * h - n * w, m + u * h + n * w, m - u * h + n * w]
    ax.add_patch(mp.Polygon(pts, closed=True, fill=False, color="black", lw=lw))
    ax.text(*(m + n * off), label, ha="center", va="center", fontsize=14)


def terminals(pts, dirs):
    for P, dv, name in zip(pts, dirs, "abc"):
        P = np.array(P)
        E = P + np.array(dv) * 0.7
        ax.plot(*zip(P, E), color="black", lw=lw)
        ax.plot(*P, "o", color="black", ms=5)
        ax.text(*(E + np.array(dv) * 0.22), name, ha="center", va="center", fontsize=14)


# 左: Δ
R = 1.3
cx = 0.0
A = np.array([cx, R])
B = np.array([cx + R * np.cos(np.deg2rad(-30)), R * np.sin(np.deg2rad(-30))])
C = np.array([cx - R * np.cos(np.deg2rad(-30)), R * np.sin(np.deg2rad(-30))])
# 外向きの法線になるよう side を選ぶ
box(A, B, "$Z_\\Delta$", side=1, off=0.5)
box(B, C, "$Z_\\Delta$", side=1, off=0.45)
box(C, A, "$Z_\\Delta$", side=1, off=0.5)
terminals([A, B, C], [(0, 1), (np.cos(np.deg2rad(-30)), np.sin(np.deg2rad(-30))),
                      (-np.cos(np.deg2rad(-30)), np.sin(np.deg2rad(-30)))])
ax.text(cx, -1.75, "Δ結線", ha="center", va="center", fontsize=14)

# 中央: 等号
ax.text(3.0, 0.2, "=", ha="center", va="center", fontsize=26)
ax.text(3.0, -0.55, "線から見て同じ", ha="center", va="center", fontsize=11)

# 右: Y
cx = 6.0
N = np.array([cx, 0.0])
L = 1.5
ends = []
dirs = []
for ang in [90, -30, 210]:
    dv = np.array([np.cos(np.deg2rad(ang)), np.sin(np.deg2rad(ang))])
    E = N + dv * L
    side = 1 if ang != 90 else -1
    box(N, E, "$Z_Y$", side=1 if ang == 210 else -1, off=0.45)
    ends.append(E)
    dirs.append(dv)
terminals(ends, dirs)
ax.plot(*N, "o", color="black", ms=6)
ax.text(cx, -1.75, "Y結線", ha="center", va="center", fontsize=14)

ax.text(3.0, 2.3, "$Z_\\Delta = 3\\,Z_Y$", ha="center", va="center", fontsize=17)

ax.set_xlim(-2.4, 8.4)
ax.set_ylim(-2.1, 2.8)
save(fig)
