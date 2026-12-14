from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.4, 4.4)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 6.4)
ax.set_ylim(-1.0, 4.8)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
thin = dict(arrowstyle="-|>", mutation_scale=16, lw=1.3, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((3, 0), (3, 4.2), **thin))
ax.add_patch(mp.FancyArrowPatch((3.5, 4.2), (3.5, 1.6), **thin))
ax.plot([3, 3.5], [4.2, 4.2], color="black", lw=1, ls=":")
ax.plot([3, 3.5], [1.6, 1.6], color="black", lw=1, ls=":")
ax.add_patch(mp.FancyArrowPatch((0, 0), (3, 1.6), **kw))

ax.text(1.5, -0.2, "$R$", ha="center", va="top", fontsize=15)
ax.text(2.85, 2.9, "$X_L$\n上向き", ha="right", va="center", fontsize=13)
ax.text(3.65, 3.0, "$X_C$\n下向き", ha="left", va="center", fontsize=13)
ax.add_patch(mp.FancyArrowPatch((4.2, 0), (4.2, 1.6), arrowstyle="<|-|>", mutation_scale=12,
                                lw=1, color="black", shrinkA=0, shrinkB=0))
ax.plot([3.6, 4.35], [1.6, 1.6], color="black", lw=1, ls=":")
ax.plot([3.1, 4.35], [0, 0], color="black", lw=1, ls=":")
ax.text(4.35, 0.8, "残り\n$X_L - X_C$", ha="left", va="center", fontsize=13)
ax.text(1.2, 1.0, "$Z$", ha="right", va="bottom", fontsize=15)
save(fig)
