from figlib import plot, save
import matplotlib.patches as pa

# 巻数を2倍: 磁束も2倍、それを貫かれる巻数も2倍 → 鎖交磁束は4倍
fig, ax = plot(4.8, 3.6)
ax.set_aspect("equal")
ax.axis("off")
ax.add_patch(pa.Rectangle((0, 0), 1, 1, facecolor="0.6", edgecolor="black", lw=1.5))
ax.text(0.5, -0.25, "巻数 $N$", ha="center", va="top", fontsize=12)
ax.text(-0.15, 0.5, "磁束 $\\Phi$", ha="right", va="center", fontsize=12)
ax.text(0.5, 1.15, "鎖交磁束 $N\\Phi$", ha="center", va="bottom", fontsize=13)
x0 = 3.2
for i in range(2):
    for j in range(2):
        ax.add_patch(pa.Rectangle((x0 + i, j), 1, 1, facecolor="0.6" if i == j == 0 else "0.9",
                                  edgecolor="black", lw=1.5))
ax.text(x0 + 1, -0.25, "巻数 $2N$", ha="center", va="top", fontsize=12)
ax.text(x0 - 0.15, 1.0, "磁束 $2\\Phi$", ha="right", va="center", fontsize=12)
ax.text(x0 + 1, 2.15, "鎖交磁束 $4N\\Phi$", ha="center", va="bottom", fontsize=13)
ax.set_xlim(-1.6, 5.4)
ax.set_ylim(-0.8, 2.7)
save(fig)
