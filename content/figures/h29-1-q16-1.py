from figlib import plot, save

fig, ax = plot(5.0, 3.6)
P, Q = 3.0, 1.4
kw = dict(arrowstyle="-|>", mutation_scale=16, lw=2, color="black")

# 有効電力
ax.annotate("", xy=(P, 0), xytext=(0, 0), arrowprops=kw)
ax.text(P / 2, -0.15, "有効電力 $P$", ha="center", va="top", fontsize=14)
# 皮相電力 (S 開)
ax.annotate("", xy=(P, Q), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", mutation_scale=14, lw=1.4, ls="--", color="black"))
ax.text(1.2, 0.75, "S 開", ha="center", va="bottom", fontsize=13)
# コイルの遅れ無効電力 (上向き)
ax.annotate("", xy=(P, Q), xytext=(P, 0), arrowprops=kw)
ax.text(P - 0.1, Q * 0.3, "コイル $Q_L$", ha="right", va="center", fontsize=14)
# コンデンサの進み無効電力 (下向き, 横にずらす)
ax.annotate("", xy=(P + 0.35, 0), xytext=(P + 0.35, Q),
            arrowprops=dict(arrowstyle="-|>", mutation_scale=16, lw=3.5, color="0.5"))
ax.plot([P, P + 0.35], [Q, Q], ls=":", color="black", lw=1)
ax.text(P + 0.5, Q * 0.55, "コンデンサ\n$Q_C$", ha="left", va="center", fontsize=14)

ax.text(P / 2, -0.6, "S 閉: $Q_C = Q_L$ なら $P$ だけ残り力率 1",
        ha="center", va="top", fontsize=13)

ax.set_xlim(-0.2, 4.9)
ax.set_ylim(-1.0, 1.6)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
