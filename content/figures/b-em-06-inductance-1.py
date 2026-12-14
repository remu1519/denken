from figlib import plot, save

fig, ax = plot(5.0, 3.4)
I = 1.0
ax.plot([0, 1.25], [0, 1.25], color="black", lw=1.8)
ax.fill([0, I, I], [0, 0, I], color="0.85", ec="none")
ax.plot([I, I], [0, I], color="black", lw=1.0, ls="--")
ax.plot([0, I], [I, I], color="black", lw=1.0, ls="--")
ax.text(0.68, 0.28, "面積が\n$\\frac{1}{2}LI^2$", ha="center", va="center", fontsize=14)
ax.text(1.27, 1.2, "傾き $L$", ha="left", va="center", fontsize=13)
ax.set_xticks([I]); ax.set_xticklabels(["$I$"], fontsize=14)
ax.set_yticks([I]); ax.set_yticklabels(["$LI$"], fontsize=14)
ax.set_xlim(0, 1.6); ax.set_ylim(0, 1.45)
ax.set_xlabel("電流 [A]", fontsize=12)
ax.set_ylabel("磁束鎖交数 [Wb]", fontsize=12)
save(fig)
