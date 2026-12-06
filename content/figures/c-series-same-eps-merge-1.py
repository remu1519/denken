from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 3.8)

w = 3.0
# 上の極板 +Q、中の極板 (上面 -Q / 下面 +Q)、下の極板 -Q
ys = [6.0, 4.0, 0.0]
ax.add_patch(Rectangle((0, 4.15), w, 1.7, color="0.85", zorder=0))
ax.add_patch(Rectangle((0, 0.15), w, 3.7, color="0.85", zorder=0))
ax.plot([0, w], [6.0, 6.0], color="black", lw=3)
ax.add_patch(Rectangle((0, 3.85), w, 0.3, color="black"))
ax.plot([0, w], [0.0, 0.0], color="black", lw=3)

ax.text(w + 0.2, 6.15, "$+Q$", va="center", fontsize=13)
ax.text(w + 0.2, 4.35, "$-Q$", va="center", fontsize=13)
ax.text(w + 0.2, 3.65, "$+Q$", va="center", fontsize=13)
ax.text(w + 0.2, -0.15, "$-Q$", va="center", fontsize=13)
ax.text(w + 1.0, 4.0, "中の導体は\n押し分けるだけ", va="center", fontsize=11)

# 電気力線: 上から下まで同じ本数・同じ間隔
for x in [0.5, 1.5, 2.5]:
    for top, bot in [(6.0, 4.15), (3.85, 0.0)]:
        ax.annotate("", xy=(x, bot + 0.05), xytext=(x, top - 0.05),
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2,
                                    mutation_scale=10, shrinkA=0, shrinkB=0))

ax.text(w / 2, -1.0, "どの隙間も同じ本数 → 同じ $D$ → 同じ $E$", ha="center", fontsize=12)
ax.set_xlim(-0.3, 6.2)
ax.set_ylim(-1.5, 6.8)
ax.axis("off")
save(fig)
