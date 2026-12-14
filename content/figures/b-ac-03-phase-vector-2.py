from figlib import plot, save
import numpy as np
import matplotlib.patches as mp

fig, ax = plot(5.6, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.6, 6.2)
ax.set_ylim(-0.9, 3.6)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (4, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((0, 0), (0, 3), **kw))
ax.add_patch(mp.FancyArrowPatch((4, 0), (4, 3), shrinkA=0, shrinkB=0,
                                arrowstyle="-|>", mutation_scale=20, lw=1.5, ls="--", color="black"))
ax.add_patch(mp.FancyArrowPatch((0, 0), (4, 3), shrinkA=0, shrinkB=0,
                                arrowstyle="-|>", mutation_scale=22, lw=3, color="black"))

ax.text(2, -0.25, "$V_1 = 4$", ha="center", va="top", fontsize=15)
ax.text(-0.15, 1.5, "$V_2 = 3$", ha="right", va="center", fontsize=15)
ax.text(4.15, 1.5, "$V_2$ を\n平行に移す", ha="left", va="center", fontsize=12)
ax.text(1.85, 1.75, "和$=5$", ha="right", va="bottom", fontsize=15)
ax.add_patch(mp.Arc((0, 0), 1.6, 1.6, theta1=0, theta2=np.degrees(np.arctan2(3, 4)), lw=1.3))
ax.text(0.95, 0.28, "$\\varphi$", ha="left", va="center", fontsize=14)
save(fig)
