from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.0, 3.0)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.8, 10.8)
ax.set_ylim(-2.2, 2.0)

# 円柱状の導線
L = 8.0
x0 = 1.0
r = 0.9
ax.plot([x0, x0 + L], [r, r], color="black", lw=2)
ax.plot([x0, x0 + L], [-r, -r], color="black", lw=2)
ax.add_patch(mp.Ellipse((x0, 0), 0.8, 2 * r, fill=False, color="black", lw=2))
ax.add_patch(mp.Arc((x0 + L, 0), 0.8, 2 * r, theta1=-90, theta2=90, color="black", lw=2))
ax.text(x0, 1.2, "断面積 S", ha="center", va="bottom", fontsize=13)

# 長さ
ax.annotate("", xy=(x0 + L, -1.35), xytext=(x0, -1.35),
            arrowprops=dict(arrowstyle="<|-|>", color="black", lw=1.4, mutation_scale=16))
ax.text(x0 + L / 2, -1.55, "長さ l", ha="center", va="top", fontsize=13)

# 電流
ax.annotate("", xy=(x0 + L - 1.5, 0), xytext=(x0 + 1.5, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=2.0, mutation_scale=20))
ax.text(x0 + L / 2, 0.15, "電流", ha="center", va="bottom", fontsize=13)
save(fig)
