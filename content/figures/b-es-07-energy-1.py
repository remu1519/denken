from figlib import plot, save

fig, ax = plot(5.0, 3.6)
# Q-V の直線。Q を横軸、そのときの電圧を縦軸にとる
ax.plot([0, 4], [0, 4], color="black", lw=2.0)
# 少しずつ運ぶ電荷の細い柱
for i in range(8):
    q = i * 0.5
    v = q + 0.25
    ax.fill_between([q, q + 0.5], 0, v, facecolor="none", edgecolor="black",
                    hatch="///", lw=0.8)
ax.plot([4, 4], [0, 4], color="black", lw=1.2, ls="--")
ax.plot([0, 4], [4, 4], color="black", lw=1.2, ls="--")
ax.set_xlim(0, 5.0)
ax.set_ylim(0, 4.8)
ax.set_xticks([4])
ax.set_xticklabels(["$Q$"], fontsize=15)
ax.set_yticks([4])
ax.set_yticklabels(["$V$"], fontsize=15)
ax.text(1.0, 3.3, "三角形の面積\n$= \\frac{1}{2}QV$", fontsize=14, ha="center", va="center")
ax.set_xlabel("たまった電荷 [C]", fontsize=13)
ax.set_ylabel("そのときの電圧 [V]", fontsize=13)
save(fig)
