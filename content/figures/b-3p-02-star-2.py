from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.6, 5.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.3, 2.6)
ax.set_ylim(-1.15, 1.35)


def vec(deg, r=1.0):
    t = np.deg2rad(deg)
    return np.array([r * np.cos(t), r * np.sin(t)])


def arrow(p0, p1, ls="-", lw=1.8):
    ax.add_patch(mp.FancyArrowPatch(tuple(p0), tuple(p1), arrowstyle="-|>", mutation_scale=16,
                                    lw=lw, color="black", linestyle=ls, shrinkA=0, shrinkB=0))


O = np.array([0.0, 0.0])
Va = vec(0)
Vb = vec(-120)
mVb = vec(60)
Vab = Va + mVb

arrow(O, Va)
arrow(O, Vb)
arrow(O, mVb, ls="--", lw=1.4)
# ひし形の残り2辺
ax.plot([Va[0], Vab[0]], [Va[1], Vab[1]], color="black", lw=1.0, ls=":")
ax.plot([mVb[0], Vab[0]], [mVb[1], Vab[1]], color="black", lw=1.0, ls=":")
arrow(O, Vab, lw=2.4)

ax.text(Va[0] + 0.05, Va[1] - 0.08, "$V_a$", ha="left", va="top", fontsize=15)
ax.text(Vb[0] - 0.05, Vb[1], "$V_b$", ha="right", va="center", fontsize=15)
ax.text(mVb[0] - 0.08, mVb[1] + 0.02, "$-V_b$", ha="right", va="bottom", fontsize=15)
ax.text(Vab[0] + 0.05, Vab[1] + 0.03, "$V_{ab}=V_a-V_b$", ha="left", va="bottom", fontsize=15)
ax.text(1.32, 0.3,"長さは$V_a$の$\\sqrt{3}$倍", ha="left", va="center", fontsize=12)

# 30度の弧
ax.add_patch(mp.Arc((0, 0), 0.7, 0.7, theta1=0, theta2=30, lw=1.2, color="black"))
ax.text(0.42, 0.1, "30°", ha="left", va="center", fontsize=13)
ax.add_patch(mp.Arc((0, 0), 0.45, 0.45, theta1=30, theta2=60, lw=1.2, color="black"))
ax.text(0.27, 0.27, "30°", ha="center", va="center", fontsize=11)

ax.plot(0, 0, "o", color="black", ms=4)
save(fig)
