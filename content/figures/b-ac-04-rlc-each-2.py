from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.4, 4.2)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-2.2, 5.6)
ax.set_ylim(-2.8, 2.8)

kw = dict(arrowstyle="-|>", mutation_scale=20, lw=2, color="black", shrinkA=0, shrinkB=0)
ax.add_patch(mp.FancyArrowPatch((0, 0), (4.2, 0), arrowstyle="-|>", mutation_scale=20,
                                lw=1.2, ls="--", color="black", shrinkA=0, shrinkB=0))
ax.add_patch(mp.FancyArrowPatch((0, 0), (2.4, 0), **kw))
ax.add_patch(mp.FancyArrowPatch((0, 0), (0, 2.3), **kw))
ax.add_patch(mp.FancyArrowPatch((0, 0), (0, -2.3), **kw))

ax.text(4.3, 0, "電圧 $V$\n(基準)", ha="left", va="center", fontsize=13)
ax.text(1.3, -0.2, "$I_R$  同相", ha="center", va="top", fontsize=13)
ax.text(0.2, 2.2, "$I_C$  90° 進み", ha="left", va="center", fontsize=13)
ax.text(0.2, -2.2, "$I_L$  90° 遅れ", ha="left", va="center", fontsize=13)
ax.text(-0.2, 1.2, "コンデンサ", ha="right", va="center", fontsize=12)
ax.text(-0.2, -1.2, "コイル", ha="right", va="center", fontsize=12)
ax.text(-0.2, 0.25, "抵抗", ha="right", va="center", fontsize=12)
save(fig)
