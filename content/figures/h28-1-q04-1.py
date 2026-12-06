from figlib import plot, save
import numpy as np
from matplotlib.patches import Rectangle

# 一様磁界中の中空円筒鉄心 (2次元) の磁束線
mu, a, b, H0 = 30.0, 0.6, 1.0, 1.0
# 磁位: 外 (-H0 r + A/r)cos, 殻 (Bc r + C/r)cos, 内 D r cos
M = np.array([
    [1 / b, -b, -1 / b, 0],
    [-1 / b**2, -mu, mu / b**2, 0],
    [0, a, 1 / a, -a],
    [0, mu, -mu / a**2, -1],
])
rhs = np.array([H0 * b, H0, 0, 0])
A, Bc, C, D = np.linalg.solve(M, rhs)

x = np.linspace(-2.7, 2.7, 600)
y = np.linspace(-1.9, 1.9, 450)
X, Y = np.meshgrid(x, y)
R = np.hypot(X, Y)
T = np.arctan2(Y, X)
# 流れ関数 (B の流線)
psi = np.where(R > b, (H0 * R + A / R) * np.sin(T),
      np.where(R > a, mu * (-Bc * R + C / R) * np.sin(T), -D * R * np.sin(T)))

fig, ax = plot(5.4, 4.0)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 300)
ax.fill(np.r_[b * np.cos(th), a * np.cos(th[::-1])], np.r_[b * np.sin(th), a * np.sin(th[::-1])],
        color="0.82", lw=0)
ax.plot(b * np.cos(th), b * np.sin(th), color="black", lw=1.2)
ax.plot(a * np.cos(th), a * np.sin(th), color="black", lw=1.2)
pos = np.arange(0.12, 1.8, 0.24)
levels = np.r_[-pos[::-1], pos]
ax.contour(X, Y, psi, levels=levels, colors="black", linewidths=1.0, linestyles="solid")
ax.add_patch(Rectangle((-3.3, -1.9), 0.6, 3.8, fc="0.6", ec="black"))
ax.add_patch(Rectangle((2.7, -1.9), 0.6, 3.8, fc="0.6", ec="black"))
ax.text(-3.0, 0, "N", ha="center", va="center", fontsize=16, bbox=dict(fc="white", ec="none", pad=1))
ax.text(3.0, 0, "S", ha="center", va="center", fontsize=16, bbox=dict(fc="white", ec="none", pad=1))
ax.plot(0, 0, "o", color="black", ms=5)
ax.text(0, -0.15, "A", ha="center", va="top", fontsize=14)
ax.text(0, -2.3, "磁束は鉄の壁に集まり、中空部はほぼ空になる", ha="center", fontsize=12)
ax.set_xlim(-3.4, 3.4)
ax.set_ylim(-2.55, 2.0)
save(fig)
