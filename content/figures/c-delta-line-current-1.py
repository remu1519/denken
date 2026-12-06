from figlib import plot, save
import numpy as np

# Iab と -Ica を足すと I1。120° 開いた2本の差は √3 倍、30° 遅れる
fig, ax = plot(5.6, 4.6)
ax.axis("off")


def vec(p0, p1, lw=2.0, ls="-"):
    ax.annotate("", xy=tuple(p1), xytext=tuple(p0),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=lw,
                                linestyle=ls, mutation_scale=16))


def pol(r, deg):
    t = np.deg2rad(deg)
    return np.array([r * np.cos(t), r * np.sin(t)])


o = np.array([0.0, 0.0])
iab = pol(2, -30)
ica = pol(2, 90)
s = iab - ica
vec(o, iab, lw=2.0)
ax.text(iab[0] + 0.12, iab[1] + 0.05, "$\\dot{I}_{ab}$", fontsize=15)
vec(o, ica, lw=1.4, ls="--")
ax.text(ica[0] + 0.12, ica[1] - 0.2, "$\\dot{I}_{ca}$", fontsize=15)
vec(iab, s, lw=1.4)
ax.text(iab[0] + 0.12, iab[1] - 1.0, "$-\\dot{I}_{ca}$", fontsize=15)
vec(o, s, lw=2.8)
ax.text(s[0] - 0.3, s[1] - 0.4, "$\\dot{I}_1$", fontsize=15)

th = np.deg2rad(np.linspace(-60, -30, 20))
ax.plot(0.8 * np.cos(th), 0.8 * np.sin(th), color="black", lw=1)
ax.text(0.8, -0.75, "$30^\\circ$", fontsize=13)
ax.text(-1.4, -3.9, "$\\dot{I}_1 = \\dot{I}_{ab} - \\dot{I}_{ca}$:長さ $\\sqrt{3}$ 倍、$30^\\circ$ 遅れ", fontsize=12)

ax.set_xlim(-1.6, 3.4)
ax.set_ylim(-4.1, 2.4)
ax.set_aspect("equal")
save(fig)
