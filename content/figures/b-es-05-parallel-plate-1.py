from figlib import plot, save

fig, ax = plot(5.0, 3.8)
ax.set_axis_off()
ax.set_xlim(0, 10)
ax.set_ylim(0, 7.4)
ax.set_aspect("equal")

L, R = 3.0, 7.0
y0, y1 = 1.4, 6.6
ax.plot([L, L], [y0, y1], color="black", lw=4)
ax.plot([R, R], [y0, y1], color="black", lw=4)
ax.text(L - 0.35, 4.0, "$+Q$", fontsize=16, ha="right", va="center")
ax.text(R + 0.35, 4.0, "$-Q$", fontsize=16, ha="left", va="center")
# 等間隔でまっすぐな電気力線
for y in (1.9, 2.75, 3.6, 4.45, 5.3, 6.15):
    ax.annotate("", xy=(R - 0.1, y), xytext=(L + 0.1, y),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, mutation_scale=14))
# 間隔 d
ax.annotate("", xy=(R, 0.75), xytext=(L, 0.75),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.text(5.0, 0.3, "間隔 $d$", fontsize=14, ha="center", va="center")
ax.text(5.0, 7.0, "どこでも同じ電界 $E$", fontsize=14, ha="center", va="center")
ax.text(L - 0.35, 6.3, "面積 $S$", fontsize=13, ha="right", va="center")
save(fig)
