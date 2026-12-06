from figlib import plot, save

fig, axes = plot(5.6, 3.6)
fig.clf()
ax1 = fig.add_axes([0.02, 0.05, 0.46, 0.85])
ax2 = fig.add_axes([0.52, 0.05, 0.46, 0.85])

for ax, w, title in [(ax1, 1.0, "逆電圧 小"), (ax2, 3.0, "逆電圧 大")]:
    ax.axis("off")
    left = 5 - w / 2
    right = 5 + w / 2
    ax.plot([0, 10, 10, 0, 0], [0, 0, 4, 4, 0], color="black", lw=1.6)
    ax.fill_between([left, right], 0, 4, color="0.85")
    ax.plot([left, left], [0, 4], color="black", lw=1.0, ls="--")
    ax.plot([right, right], [0, 4], color="black", lw=1.0, ls="--")
    ax.text(1.4, 2.0, "p", fontsize=15, ha="center", va="center")
    ax.text(8.6, 2.0, "n", fontsize=15, ha="center", va="center")
    ax.annotate("", xy=(right, 0.8), xytext=(left, 0.8),
                arrowprops=dict(arrowstyle="<->", color="black", lw=1.4))
    ax.text(5, 1.2, "$d$", fontsize=15, ha="center")
    ax.text(5, 4.6, title, fontsize=13, ha="center")
    ax.set_xlim(-0.3, 10.3)
    ax.set_ylim(-0.3, 5.3)

ax1.text(5, -0.9, "$d$ 狭い → $C$ 大", fontsize=12, ha="center")
ax2.text(5, -0.9, "$d$ 広い → $C$ 小", fontsize=12, ha="center")
ax1.set_ylim(-1.4, 5.3)
ax2.set_ylim(-1.4, 5.3)
save(fig)
