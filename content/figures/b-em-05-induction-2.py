from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.8, 3.8)
ax.set_aspect("equal")
ax.axis("off")

top, bot = 1.2, -1.2
# レール
ax.plot([-2.6, 3.4], [top, top], color="black", lw=1.8)
ax.plot([-2.6, 3.4], [bot, bot], color="black", lw=1.8)
# 左端の抵抗
ax.plot([-2.6, -2.6], [top, 0.5], color="black", lw=1.8)
ax.plot([-2.6, -2.6], [-0.5, bot], color="black", lw=1.8)
ax.add_patch(mp.Rectangle((-2.8, -0.5), 0.4, 1.0, fc="white", ec="black", lw=1.6))
ax.text(-3.0, 0, "$R$", ha="right", va="center", fontsize=14)

# 紙面の奥向きの磁界（×印）
for x in (-1.6, -0.6, 0.4, 2.6, 3.2):
    for y in (-0.6, 0.6):
        ax.text(x, y, "×", ha="center", va="center", fontsize=13)
ax.text(0.4, 1.75, "磁束密度 $B$ は紙面の奥向き", ha="center", fontsize=12)

# 導体棒
xr = 1.3
ax.plot([xr, xr], [bot - 0.15, top + 0.15], color="black", lw=4)
ax.annotate("", xy=(xr + 1.1, -1.75), xytext=(xr, -1.75),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.8, mutation_scale=18))
ax.text(xr + 1.25, -1.75, "速さ $v$", va="center", fontsize=13)
# 棒の中の起電力の向き（上向き）
ax.annotate("", xy=(xr + 0.3, 0.7), xytext=(xr + 0.3, -0.7),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, mutation_scale=14))
ax.text(xr + 0.45, 0, "$e$", va="center", fontsize=14)
# 長さ l
ax.annotate("", xy=(-1.1, top - 0.05), xytext=(-1.1, bot + 0.05),
            arrowprops=dict(arrowstyle="<->", color="black", lw=0.9, mutation_scale=10))
ax.text(-1.0, 0, "$l$", va="center", fontsize=14)

ax.set_xlim(-3.4, 3.6)
ax.set_ylim(-2.1, 2.0)
save(fig)
