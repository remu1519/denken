from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 4.0)
ax.set_aspect("equal")
ax.axis("off")

# 面積 S の面（斜めから見た平行四辺形）
quad = [(-1.6, -0.9), (1.0, -0.9), (1.8, 0.5), (-0.8, 0.5)]
ax.add_patch(mp.Polygon(quad, closed=True, fc="0.9", ec="black", lw=1.6, zorder=1))

# 面を下から上へ貫く磁束の線
xs = [-0.9, -0.3, 0.3, 0.9]
ys_off = [-0.45, 0.05]
for x in xs:
    for yo in ys_off:
        xx = x + (yo + 0.9) * 0.57 - 0.25
        ax.annotate("", xy=(xx, yo + 1.9), xytext=(xx, yo - 1.3),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2,
                                    mutation_scale=14), zorder=2)

ax.text(2.0, -0.4, "面積 $S$", fontsize=14, va="center")
ax.text(2.0, 1.9, "磁束密度 $B$\n= 1 [m²] あたりの\n   磁束の量", fontsize=12, va="center")
ax.text(0.1, -2.4, "面を貫く磁束  $\\Phi = BS$", ha="center", fontsize=14)
ax.set_xlim(-2.0, 4.2)
ax.set_ylim(-2.8, 2.7)
save(fig)
