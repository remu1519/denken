from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 3.4)
ax.set_aspect("equal")
ax.axis("off")

# 左: 鉄心とコイル
ax.add_patch(mp.Rectangle((0, 0), 3.0, 2.6, fc="0.85", ec="black", lw=1.6))
ax.add_patch(mp.Rectangle((0.6, 0.6), 1.8, 1.4, fc="white", ec="black", lw=1.6))
for i in range(5):
    y = 0.75 + i * 0.27
    ax.plot([-0.15, 0.75], [y, y + 0.12], color="black", lw=1.4)
ax.text(-0.3, 1.3, "$N$ 回", ha="right", va="center", fontsize=14)
ax.annotate("", xy=(-0.15, 0.4), xytext=(-0.8, 0.4),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=14))
ax.text(-0.85, 0.4, "$I$", ha="right", va="center", fontsize=14)
# 磁束の輪
ax.add_patch(mp.FancyBboxPatch((0.3, 0.3), 2.4, 2.0, boxstyle="round,pad=0,rounding_size=0.25",
                               fc="none", ec="black", lw=1.2, ls="--"))
ax.annotate("", xy=(1.7, 2.3), xytext=(1.3, 2.3),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))
ax.text(1.5, 2.85, "磁束 $\\Phi$", ha="center", fontsize=14)
ax.text(1.5, -0.45, "磁気回路", ha="center", fontsize=14)

# 矢印
ax.annotate("", xy=(4.0, 1.3), xytext=(3.3, 1.3),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6, mutation_scale=18))

# 右: 等価な回路
x0, x1, y0, y1 = 5.6, 8.2, 0.2, 2.4
ax.plot([x0, x0, x1, x1, x0], [y0, y1, y1, y0, y0], color="black", lw=1.6)
ax.add_patch(mp.Circle((x0, 1.3), 0.35, fc="white", ec="black", lw=1.6))
ax.text(x0 - 0.5, 1.3, "$NI$", ha="right", va="center", fontsize=14)
ax.add_patch(mp.Rectangle((x1 - 0.22, 0.75), 0.44, 1.1, fc="white", ec="black", lw=1.6))
ax.text(x1 + 0.35, 1.3, "$R_m$", ha="left", va="center", fontsize=14)
ax.annotate("", xy=(7.2, y1), xytext=(6.6, y1),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))
ax.text(6.9, 2.75, "$\\Phi$", ha="center", fontsize=14)
ax.text(6.9, -0.45, "電気回路に置きかえる", ha="center", fontsize=14)

ax.set_xlim(-1.5, 9.2)
ax.set_ylim(-0.8, 3.2)
save(fig)
