from figlib import plot, save

fig, ax = plot(5.2, 3.6)
ax.axis("off")

# p 領域・空乏層・n 領域
ax.plot([0, 10, 10, 0, 0], [0, 0, 3, 3, 0], color="black", lw=1.6)
ax.fill_between([4, 6], 0, 3, color="0.85")
ax.text(2, 0.3, "p 形", ha="center", fontsize=14)
ax.text(8, 0.3, "n 形", ha="center", fontsize=14)

# 光
for x in [4.4, 5.6]:
    ax.annotate("", xy=(x, 3.0), xytext=(x + 0.8, 4.2),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.6, ls="--"))
ax.text(6.6, 4.0, "光", fontsize=13)

# 生成された対
ax.plot(5.0, 2.0, "o", color="black", ms=10)
ax.plot(5.0, 1.2, "o", mfc="white", mec="black", mew=1.5, ms=11)
ax.annotate("", xy=(7.6, 2.0), xytext=(5.3, 2.0),
            arrowprops=dict(arrowstyle="->", color="black", lw=2))
ax.annotate("", xy=(2.4, 1.2), xytext=(4.7, 1.2),
            arrowprops=dict(arrowstyle="->", color="black", lw=2))
ax.text(7.8, 1.9, "電子", fontsize=12, va="center")
ax.text(1.2, 1.2, "正孔", fontsize=12, va="center")

# 電極の極性
ax.text(-0.5, 1.5, "+", fontsize=20, ha="center", va="center")
ax.text(10.5, 1.5, "−", fontsize=20, ha="center", va="center")

ax.set_xlim(-1.0, 11.0)
ax.set_ylim(-0.3, 4.6)
save(fig)
