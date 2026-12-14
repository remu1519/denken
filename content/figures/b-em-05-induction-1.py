from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.8, 3.6)
ax.set_aspect("equal")
ax.axis("off")

# 棒磁石（N 極をコイルへ向ける）
ax.add_patch(mp.Rectangle((-4.0, -0.45), 1.2, 0.9, fc="white", ec="black", lw=1.6))
ax.add_patch(mp.Rectangle((-2.8, -0.45), 1.2, 0.9, fc="0.85", ec="black", lw=1.6))
ax.text(-3.4, 0, "S", ha="center", va="center", fontsize=18)
ax.text(-2.2, 0, "N", ha="center", va="center", fontsize=18)
ax.annotate("", xy=(-1.7, 0.95), xytext=(-3.3, 0.95),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.8, mutation_scale=18))
ax.text(-2.5, 1.35, "近づける", ha="center", va="center", fontsize=12)

# コイル（輪を斜めから見た楕円を3つ）
for x in (0.6, 1.1, 1.6):
    ax.add_patch(mp.Ellipse((x, 0), 0.55, 2.2, fc="none", ec="black", lw=1.6))

# 磁石の磁束（右向き、実線）
ax.annotate("", xy=(2.6, 0.45), xytext=(-1.5, 0.45),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, mutation_scale=14))
ax.text(2.7, 0.55, "磁石の磁束が増える", fontsize=11, va="center")

# コイルがつくる磁束（左向き、破線）
ax.annotate("", xy=(-0.2, -0.45), xytext=(2.6, -0.45),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4, ls="--", mutation_scale=14))
ax.text(2.7, -0.55, "誘導電流の磁束は逆向き", fontsize=11, va="center")

ax.text(1.0, -1.75, "コイルの左端が N 極になって磁石を押し返す", ha="center", fontsize=12)

ax.set_xlim(-4.2, 6.2)
ax.set_ylim(-2.1, 1.7)
save(fig)
