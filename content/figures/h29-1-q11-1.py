from figlib import plot, save

fig, ax = plot(5.2, 3.2)
ax.axis("off")

# p 領域・空乏層・n 領域
ax.plot([0, 10, 10, 0, 0], [0, 0, 3, 3, 0], color="black", lw=1.6)
ax.fill_between([4, 6], 0, 3, color="0.85")
ax.plot([4, 4], [0, 3], color="black", lw=1, ls=":")
ax.plot([6, 6], [0, 3], color="black", lw=1, ls=":")
ax.text(2, 3.3, "p 形", ha="center", fontsize=14)
ax.text(8, 3.3, "n 形", ha="center", fontsize=14)
ax.text(5, 3.3, "空乏層", ha="center", fontsize=12)

# 正孔と電子
for x, y in [(0.8, 2.2), (2.0, 1.5), (3.2, 2.3), (1.2, 0.8), (3.0, 0.7)]:
    ax.plot(x, y, "o", mfc="white", mec="black", mew=1.5, ms=10)
for x, y in [(7.0, 2.2), (8.2, 1.5), (9.2, 2.3), (6.9, 0.8), (8.8, 0.7)]:
    ax.plot(x, y, "o", color="black", ms=9)
ax.text(2, -0.55, "正孔 ○", ha="center", fontsize=12)
ax.text(8, -0.55, "電子 ●", ha="center", fontsize=12)

# 接合部の電界 n→p
ax.annotate("", xy=(4.2, 1.5), xytext=(5.8, 1.5),
            arrowprops=dict(arrowstyle="->", color="black", lw=2))
ax.text(5, 1.9, "電界", ha="center", fontsize=12)

ax.set_xlim(-0.3, 10.3)
ax.set_ylim(-1.0, 3.8)
save(fig)
