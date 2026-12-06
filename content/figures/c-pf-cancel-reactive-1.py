from figlib import plot, save

# 電圧を基準に、コイルの電流は 90° 遅れ、コンデンサの電流は 90° 進む
fig, ax = plot(4.8, 4.4)
arrow = dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=18)
ax.annotate("", xy=(4.2, 0), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=14))
ax.text(4.3, 0, "電圧", va="center", fontsize=13)
ax.annotate("", xy=(0, -2.5), xytext=(0, 0), arrowprops=arrow)
ax.text(0.35, -1.9, "コイルの電流\n90° 遅れ", va="center", fontsize=13)
ax.plot([-0.6, -0.6], [0, 2.2], color="black", lw=2.2, ls=":")
ax.annotate("", xy=(-0.6, 2.5), xytext=(-0.6, 2.1), arrowprops=arrow)
ax.text(-0.25, 1.9, "コンデンサの電流\n90° 進み", va="center", fontsize=13)
ax.set_xlim(-1.0, 5.2)
ax.set_ylim(-3.1, 3.1)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
