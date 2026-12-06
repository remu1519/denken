from figlib import plot, save
import numpy as np

# 遅れ角 φ ≒ 62°。W1 は V_ac と I_a、W2 は V_bc と I_b を見る
phi = np.deg2rad(62)
fig, ax = plot(5.2, 5.2)
ax.set_aspect("equal")
kw = dict(head_width=0.05, head_length=0.08, length_includes_head=True, color="black")

def vec(ang, r, lw, ls="-"):
    ax.arrow(0, 0, r * np.cos(ang), r * np.sin(ang), lw=lw, ls=ls, **kw)

def arc(a0, a1, r, label, lr, la):
    t = np.linspace(a0, a1, 60)
    ax.plot(r * np.cos(t), r * np.sin(t), color="black", lw=1.0)
    ax.text(lr * np.cos(la), lr * np.sin(la), label, fontsize=13, ha="center", va="center")

v_ac = np.deg2rad(-30)
v_bc = np.deg2rad(-90)
i_a = -phi
i_b = np.deg2rad(-120) - phi

vec(v_ac, 1.0, 2.4)
vec(v_bc, 1.0, 2.4)
vec(i_a, 0.7, 1.4, "--")
vec(i_b, 0.7, 1.4, "--")
ax.text(1.0 * np.cos(v_ac) + 0.08, 1.0 * np.sin(v_ac) + 0.05, "$\\dot V_{ac}$", fontsize=14)
ax.text(0.08, -1.08, "$\\dot V_{bc}$", fontsize=14)
ax.text(0.7 * np.cos(i_a) - 0.2, 0.7 * np.sin(i_a) - 0.1, "$\\dot I_a$", fontsize=14)
ax.text(0.7 * np.cos(i_b) - 0.18, 0.7 * np.sin(i_b) - 0.06, "$\\dot I_b$", fontsize=14)

arc(i_a, v_ac, 0.45, "$\\varphi - 30^\\circ$", 0.9, (i_a + v_ac) / 2)
arc(i_b, v_bc, 0.3, "$30^\\circ + \\varphi$", 0.55, (i_b + v_bc) / 2 - 0.15)

ax.text(0.1, 0.55, "W1: 角 32° → 正", fontsize=12)
ax.text(0.1, 0.38, "W2: 角 92° → 負", fontsize=12)
ax.plot([-1.0, 1.2], [0, 0], color="black", lw=0.5)
ax.set_xlim(-1.0, 1.3)
ax.set_ylim(-1.2, 0.7)
ax.axis("off")
save(fig)
