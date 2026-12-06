from figlib import plot, save

# 抵抗の電圧とコイルの電圧は 90° ずれるので直角三角形の斜辺が全体
fig, ax = plot(4.6, 3.8)
arrow = dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=18)
ax.annotate("", xy=(3, 0), xytext=(0, 0), arrowprops=arrow)
ax.annotate("", xy=(3, 4), xytext=(3, 0), arrowprops=arrow)
ax.annotate("", xy=(3, 4), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, ls="--", mutation_scale=18))
ax.plot([2.7, 2.7, 3], [0, 0.3, 0.3], color="black", lw=1)
ax.text(1.5, -0.55, "抵抗の電圧 60 V", ha="center", fontsize=13)
ax.text(3.2, 2.0, "コイルの\n電圧 80 V", ha="left", va="center", fontsize=13)
ax.text(1.2, 2.3, "電源 100 V", ha="right", fontsize=13)
ax.set_xlim(-0.3, 5.0)
ax.set_ylim(-0.9, 4.4)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
