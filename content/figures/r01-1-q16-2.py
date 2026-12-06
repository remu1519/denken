from figlib import plot, save

fig, ax = plot(5.0, 4.4)
IR, IL, IC = 11.55, 11.55, 5.77
kw = dict(arrowstyle="-|>", mutation_scale=16, lw=2, color="black")
thin = dict(arrowstyle="-|>", mutation_scale=14, lw=1.4, color="0.45")

# 基準の電圧方向
ax.annotate("", xy=(15, 0), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", mutation_scale=12, lw=1, ls=":", color="black"))
ax.text(15.2, 0, "$V$", ha="left", va="center", fontsize=14)
# I_R
ax.annotate("", xy=(IR, 0), xytext=(0, 0), arrowprops=kw)
ax.text(IR / 2, 0.5, "$I_R$ = 11.5", ha="center", va="bottom", fontsize=13)
# I_L 下向き
ax.annotate("", xy=(IR + 2.2, -IL), xytext=(IR + 2.2, 0), arrowprops=thin)
ax.text(IR + 1.8, -IL * 0.85, "$I_L$ = 11.5", ha="right", va="center", fontsize=13)
# I_C 上向き (I_L の先から)
ax.annotate("", xy=(IR + 4.2, -IL + IC), xytext=(IR + 4.2, -IL), arrowprops=thin)
ax.text(IR + 4.6, -IL + IC / 2, "$I_C$ = 5.8", ha="left", va="center", fontsize=13)
# 差し引き
ax.annotate("", xy=(IR, -(IL - IC)), xytext=(IR, 0), arrowprops=kw)
ax.text(IR - 0.3, -7.0, "$I_L - I_C$ = 5.8", ha="right", va="center", fontsize=13)
# 合成
ax.annotate("", xy=(IR, -(IL - IC)), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", mutation_scale=18, lw=3, color="black"))
ax.text(4.0, -3.6, "$I$ ≒ 12.9", ha="center", va="top", fontsize=15)

ax.set_xlim(-1, 23)
ax.set_ylim(-13, 2.5)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
