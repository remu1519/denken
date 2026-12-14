from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(6.4, 3.0)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 300)
ax.plot(np.cos(th), np.sin(th), color="black", lw=1.6)
a = np.pi / 3
px, py = np.cos(a), np.sin(a)
ax.plot([-1.3, 1.3], [0, 0], color="black", lw=1)
ax.plot([0, px], [0, py], color="black", lw=1.8)
ax.add_patch(mp.Circle((px, py), 0.06, color="black"))
arc = np.linspace(0, a, 50)
ax.plot(0.35 * np.cos(arc), 0.35 * np.sin(arc), color="black", lw=1.2)
ax.text(0.45, 0.2, r"$\omega t$", fontsize=15, va="center")
ax.add_patch(mp.FancyArrowPatch((1.05 * np.cos(1.3), 1.05 * np.sin(1.3)),
                                (1.05 * np.cos(1.9), 1.05 * np.sin(1.9)),
                                connectionstyle="arc3,rad=0.25", arrowstyle="-|>",
                                mutation_scale=16, lw=1.4, color="black"))
ax.text(0, -1.45, "点が一定の速さで回る", ha="center", fontsize=12)

# 波
x0 = 1.8
s = np.linspace(0, 2 * np.pi, 300)
ax.plot([x0, x0 + 4.4], [0, 0], color="black", lw=1)
ax.plot(x0 + s * 0.7, np.sin(s), color="black", lw=2)
ax.plot([px, x0 + a * 0.7], [py, py], color="black", lw=1, ls="--")
ax.add_patch(mp.Circle((x0 + a * 0.7, py), 0.06, color="black"))
ax.text(x0 + 2.2, -1.45, "点の高さを時間に沿って描く", ha="center", fontsize=12)
ax.set_xlim(-1.4, 6.4)
ax.set_ylim(-1.7, 1.3)
save(fig)
