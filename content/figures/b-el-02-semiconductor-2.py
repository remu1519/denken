from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 3.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.8, 7.4)
ax.set_ylim(-1.4, 4.2)

N = 6
rows = [(3.0, 4, "はじめ"), (1.6, 3, "1人移る"), (0.2, 2, "もう1人移る")]
for y, empty, label in rows:
    ax.text(-0.6, y, label, ha="right", va="center", fontsize=12)
    for k in range(N):
        x = k * 1.1
        ax.add_patch(mp.Rectangle((x - 0.4, y - 0.4), 0.8, 0.8, fill=False,
                                  color="black", lw=1.4))
        if k != empty:
            ax.add_patch(mp.Circle((x, y), 0.22, color="black"))
            ax.text(x, y - 0.01, "−", ha="center", va="center", fontsize=12, color="white")
        else:
            ax.text(x, y, "空", ha="center", va="center", fontsize=12)

kw = dict(arrowstyle="-|>", mutation_scale=18, lw=2.0, color="black")
ax.add_patch(mp.FancyArrowPatch((4.4, -0.9), (1.2, -0.9), **kw))
ax.text(2.8, -1.1, "空席は左へ動く", ha="center", va="top", fontsize=12)
ax.add_patch(mp.FancyArrowPatch((1.2, 3.75), (4.4, 3.75), **kw))
ax.text(2.8, 3.95, "電子は1つずつ右へ", ha="center", va="bottom", fontsize=12)
save(fig)
