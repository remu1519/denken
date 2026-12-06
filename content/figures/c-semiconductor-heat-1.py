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

# 熱で電子が禁制帯を飛び越える。2組描く
for x in (4.0, 7.0):
    ax.annotate("", xy=(x, 4.65), xytext=(x, 0.85),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.6))
    ax.plot(x, 4.8, "o", color="black", ms=7)
    ax.plot(x, 0.7, "o", mfc="white", mec="black", mew=1.6, ms=8)

ax.text(7.4, 2.7, "熱", fontsize=13, va="center")
ax.text(5.5, 5.75, "自由電子", fontsize=12, ha="center")
ax.text(5.5, -0.35, "正孔", fontsize=12, ha="center", va="center")

# 禁制帯の幅
ax.annotate("", xy=(1.2, 4.2), xytext=(1.2, 1.2),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
ax.text(1.5, 2.7, "禁制帯", fontsize=12, va="center")

ax.set_xlim(0, 13)
ax.set_ylim(-0.7, 6.1)
save(fig)
