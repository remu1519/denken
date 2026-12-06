from figlib import plot, save

fig, ax = plot(5.0, 3.6)
ax.axis("off")

# 価電子帯と伝導帯
ax.fill_between([0, 10], 0, 1.2, color="0.8")
ax.fill_between([0, 10], 4.2, 5.4, color="0.92")
ax.plot([0, 10], [1.2, 1.2], color="black", lw=1.4)
ax.plot([0, 10], [4.2, 4.2], color="black", lw=1.4)
ax.text(10.2, 0.6, "価電子帯", va="center", fontsize=12)
ax.text(10.2, 4.8, "伝導帯", va="center", fontsize=12)

# アクセプタ準位
ax.plot([3, 7], [1.75, 1.75], color="black", lw=2, ls="--")
ax.text(10.2, 1.75, "アクセプタ準位", va="center", fontsize=12)

# 電子が価電子帯から準位へ上がる
ax.annotate("", xy=(5, 1.68), xytext=(5, 0.85),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.6))
ax.plot(5, 1.75, "o", color="black", ms=7)
ax.plot(5, 0.7, "o", mfc="white", mec="black", mew=1.6, ms=8)
ax.text(5.4, 0.45, "正孔が残る", fontsize=12, va="center")
ax.text(5.4, 2.4, "わずかなエネルギーで電子が移る", fontsize=11, va="center")

# 禁制帯の幅
ax.annotate("", xy=(1.2, 4.2), xytext=(1.2, 1.2),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.text(1.5, 3.2, "禁制帯", fontsize=12, va="center")

ax.set_xlim(0, 15)
ax.set_ylim(0, 5.6)
save(fig)
