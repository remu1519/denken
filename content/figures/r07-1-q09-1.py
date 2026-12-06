from figlib import plot, save

# 電圧を横軸にとった電流ベクトル図。負荷電流 30 A = 有効 24 A + 遅れ無効 18 A、
# R の電流 56 A は電圧と同相で有効分にだけ足される。
fig, ax = plot(5.4, 3.4)
kw = dict(arrowstyle="-|>", color="black", mutation_scale=16)


def arrow(x0, y0, x1, y1, lw=1.6, ls="-"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(kw, lw=lw, ls=ls))


# 負荷電流 30 A
arrow(0, 0, 24, -18, lw=1.6)
ax.text(14, -15, "負荷 30 A", fontsize=12, ha="right")
# 有効分 24 A
arrow(0, 0, 24, 0, lw=1.2)
ax.text(10, 2, "24 A", fontsize=12)
# R の電流 56 A (同相)
arrow(24, 0, 80, 0, lw=1.2, ls="--")
ax.text(45, 2, "$I_R$ = 56 A", fontsize=12)
# 無効分 18 A は変わらない
ax.plot([24, 24], [0, -18], color="black", lw=0.8, ls=":")
ax.plot([80, 80], [0, -18], color="black", lw=0.8, ls=":")
ax.plot([24, 80], [-18, -18], color="black", lw=0.8, ls=":")
ax.text(81.5, -10, "18 A", fontsize=12)
# 合成 82 A
arrow(0, 0, 80, -18, lw=2.6)
ax.text(40, -6.5, "合成 82 A", fontsize=12, fontweight="bold")
# 電圧の基準
ax.text(83, 1.5, "$E$ の向き", fontsize=11)

ax.set_xlim(-6, 100)
ax.set_ylim(-24, 7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
