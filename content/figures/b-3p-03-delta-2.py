from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.6, 5.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.3, 2.6)
ax.set_ylim(-1.35, 1.15)


def vec(deg, r=1.0):
    t = np.deg2rad(deg)
    return np.array([r * np.cos(t), r * np.sin(t)])


def arrow(p0, p1, ls="-", lw=1.8):
    ax.add_patch(mp.FancyArrowPatch(tuple(p0), tuple(p1), arrowstyle="-|>", mutation_scale=16,
                                    lw=lw, color="black", linestyle=ls, shrinkA=0, shrinkB=0))


O = np.array([0.0, 0.0])
Iab = vec(0)
Ica = vec(120)
mIca = vec(-60)
Ia = Iab + mIca

arrow(O, Iab)
arrow(O, Ica)
arrow(O, mIca, ls="--", lw=1.4)
ax.plot([Iab[0], Ia[0]], [Iab[1], Ia[1]], color="black", lw=1.0, ls=":")
ax.plot([mIca[0], Ia[0]], [mIca[1], Ia[1]], color="black", lw=1.0, ls=":")
arrow(O, Ia, lw=2.4)

ax.text(Iab[0] + 0.05, Iab[1] + 0.08, "$I_{ab}$", ha="left", va="bottom", fontsize=15)
ax.text(Ica[0] - 0.05, Ica[1], "$I_{ca}$", ha="right", va="center", fontsize=15)
ax.text(mIca[0] - 0.08, mIca[1] - 0.02, "$-I_{ca}$", ha="right", va="top", fontsize=15)
ax.text(Ia[0] + 0.05, Ia[1] - 0.03, "$I_a=I_{ab}-I_{ca}$", ha="left", va="top", fontsize=15)
ax.text(1.32, -0.3, "長さは$I_{ab}$の$\\sqrt{3}$倍", ha="left", va="center", fontsize=12)

ax.add_patch(mp.Arc((0, 0), 0.7, 0.7, theta1=-30, theta2=0, lw=1.2, color="black"))
ax.text(0.42, -0.1, "30°", ha="left", va="center", fontsize=13)
ax.add_patch(mp.Arc((0, 0), 0.45, 0.45, theta1=-60, theta2=-30, lw=1.2, color="black"))
ax.text(0.27, -0.27, "30°", ha="center", va="center", fontsize=11)

ax.plot(0, 0, "o", color="black", ms=4)
save(fig)
