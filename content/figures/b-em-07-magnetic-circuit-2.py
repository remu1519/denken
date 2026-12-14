from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 3.4)
ax.set_aspect("equal")
ax.axis("off")

# 左: 空隙のある鉄心
ax.add_patch(mp.Rectangle((0, 0), 3.0, 2.6, fc="0.85", ec="black", lw=1.6))
ax.add_patch(mp.Rectangle((0.6, 0.6), 1.8, 1.4, fc="white", ec="black", lw=1.6))
ax.add_patch(mp.Rectangle((2.38, 1.18), 0.64, 0.24, fc="white", ec="none"))
ax.plot([2.4, 3.0], [1.18, 1.18], color="black", lw=1.6)
ax.plot([2.4, 3.0], [1.42, 1.42], color="black", lw=1.6)
ax.text(3.15, 1.3, "空隙", ha="left", va="center", fontsize=14)
for i in range(5):
    y = 0.75 + i * 0.27
    ax.plot([-0.15, 0.75], [y, y + 0.12], color="black", lw=1.4)
ax.text(-0.3, 1.3, "$NI$", ha="right", va="center", fontsize=14)

# 右: 直列の磁気抵抗
x0, x1, y0, y1 = 6.2, 9.2, 0.2, 2.4
ax.plot([x0, x0, x1, x1, x0], [y0, y1, y1, y0, y0], color="black", lw=1.6)
ax.add_patch(mp.Circle((x0, 1.3), 0.35, fc="white", ec="black", lw=1.6))
ax.text(x0 - 0.5, 1.3, "$NI$", ha="right", va="center", fontsize=14)
ax.add_patch(mp.Rectangle((7.3, y1 - 0.2), 0.8, 0.4, fc="white", ec="black", lw=1.6))
ax.text(7.7, 2.75, "鉄心", ha="center", fontsize=14)
ax.add_patch(mp.Rectangle((x1 - 0.25, 0.6), 0.5, 1.4, fc="white", ec="black", lw=1.6))
ax.text(x1 + 0.4, 1.55, "空隙", ha="left", va="center", fontsize=14)
ax.text(x1 + 0.4, 1.05, "大きい", ha="left", va="center", fontsize=14)

ax.set_xlim(-1.0, 11.0)
ax.set_ylim(-0.3, 3.2)
save(fig)
