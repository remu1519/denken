from figlib import plot, save

fig, ax = plot(5.0, 3.2)
# 電荷一定なら引力 F は間隔によらず一定。仕事は長方形の面積
ax.fill([1, 2, 2, 1], [0, 0, 1, 1], color="0.75", lw=0)
ax.plot([0, 2.6], [1, 1], color="black", lw=2)
ax.plot([1, 1], [0, 1], color="black", lw=0.8, ls=":")
ax.plot([2, 2], [0, 1], color="black", lw=0.8, ls=":")
ax.text(1.5, 0.45, "引き離す仕事\n$W = F\\,d$", ha="center", va="center", fontsize=13)
ax.text(2.62, 1.0, "$F$ 一定", va="center", fontsize=13)
ax.set_xlim(0, 3.2)
ax.set_ylim(0, 1.4)
ax.set_xticks([1, 2])
ax.set_xticklabels(["$d$", "$2d$"])
ax.set_yticks([1])
ax.set_yticklabels(["$F$"])
ax.set_xlabel("電極間距離")
ax.set_ylabel("極板間の引力")
save(fig)
