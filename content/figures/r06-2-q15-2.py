from figlib import plot, save

# 負荷の電力三角形と、コンデンサの無効電力で縦辺を打ち消す様子
fig, ax = plot(4.8, 4.2)
arrow = dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=18)
ax.annotate("", xy=(3, 0), xytext=(0, 0), arrowprops=arrow)
ax.annotate("", xy=(3, 4), xytext=(3, 0), arrowprops=arrow)
ax.annotate("", xy=(3, 4), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, ls="--", mutation_scale=18))
ax.plot([3.6, 3.6], [4, 0.35], color="black", lw=2.2, ls=":")
ax.annotate("", xy=(3.6, 0), xytext=(3.6, 0.4), arrowprops=arrow)
ax.text(1.5, -0.6, "有効電力 4800 W", ha="center", fontsize=13)
ax.text(2.85, 2.0, "コイル\n6400 var", ha="right", va="center", fontsize=13)
ax.text(3.75, 2.0, "コンデンサ\n6400 var", ha="left", va="center", fontsize=13)
ax.set_xlim(-0.3, 6.0)
ax.set_ylim(-1.0, 4.4)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
