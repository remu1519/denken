from figlib import plot, save

fig, ax = plot(5.0, 3.6)
ax.plot([0, 9], [3, 0], color="black", lw=2)
ax.plot([0], [3], "ko", ms=8)
ax.plot([9], [0], "ko", ms=8, clip_on=False)
ax.annotate("C-E 間が導線\n$V_{CE}$ = 0, $I_C = V_{CC}/R_L$", xy=(0, 3), xytext=(2.0, 3.2),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black"))
ax.annotate("C-E 間が切れ目\n$I_C$ = 0, $V_{CE} = V_{CC}$", xy=(9, 0), xytext=(5.6, 1.4),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(0, 11)
ax.set_ylim(0, 4)
ax.set_xticks([0, 9])
ax.set_xticklabels(["0", "$V_{CC}$"])
ax.set_yticks([0, 3])
ax.set_yticklabels(["0", "$V_{CC}/R_L$"])
ax.set_xlabel("$V_{CE}$")
ax.set_ylabel("$I_C$")
save(fig)
