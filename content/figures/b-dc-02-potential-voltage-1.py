from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 4.0)
ax.axis("off")
ax.set_xlim(-0.5, 10.5)
ax.set_ylim(-1.6, 8.2)

# 基準線
ax.plot([0, 10], [0, 0], color="black", lw=2.4)
ax.text(10, -0.6, "基準 0 [V]", ha="right", va="top", fontsize=13)
for x in [0.5 + 0.8 * i for i in range(12)]:
    ax.plot([x, x - 0.4], [0, -0.4], color="black", lw=1.0)

# 点 A と B の高さ
pts = [(2.5, 6.0, "A", "6 [V]"), (7.5, 2.0, "B", "2 [V]")]
for x, h, name, v in pts:
    ax.plot([x - 1.2, x + 1.2], [h, h], color="black", lw=2.0)
    ax.text(x, h + 0.25, f"点{name}", ha="center", va="bottom", fontsize=14)
    ax.annotate("", xy=(x, h), xytext=(x, 0),
                arrowprops=dict(arrowstyle="<|-|>", color="black", lw=1.4, mutation_scale=16))
    ax.text(x + 0.2, h / 2, f"電位\n{v}", ha="left", va="center", fontsize=13)

# 電圧 = 差
ax.plot([3.7, 9.6], [6.0, 6.0], color="black", lw=1.0, ls="--")
ax.plot([8.7, 9.6], [2.0, 2.0], color="black", lw=1.0, ls="--")
ax.annotate("", xy=(9.3, 6.0), xytext=(9.3, 2.0),
            arrowprops=dict(arrowstyle="<|-|>", color="black", lw=1.8, mutation_scale=18))
ax.text(9.1, 4.0, "電圧\n4 [V]", ha="right", va="center", fontsize=14)
save(fig)
