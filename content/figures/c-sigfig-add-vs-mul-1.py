from figlib import plot, save
from matplotlib.patches import Rectangle

fig, ax = plot(5.0, 3.6)
ax.set_aspect("equal")
ax.axis("off")
a, b, da, db = 3.0, 2.0, 0.4, 0.3
ax.add_patch(Rectangle((0, 0), a + da, b + db, facecolor="0.8", edgecolor="black", ls="--", lw=1.2))
ax.add_patch(Rectangle((0, 0), a, b, facecolor="white", edgecolor="black", lw=1.8))
ax.text(a / 2, b / 2, "$ab$", fontsize=22, ha="center", va="center")
# 寸法
ax.text(a / 2, -0.3, "$a$", fontsize=16, ha="center", va="center")
ax.text(a + da / 2, -0.3, "$\\Delta a$", fontsize=14, ha="center", va="center")
ax.text(-0.3, b / 2, "$b$", fontsize=16, ha="center", va="center")
ax.text(-0.4, b + db / 2, "$\\Delta b$", fontsize=14, ha="center", va="center")
# 帯のラベル
ax.annotate("面積 $b\\Delta a$", xy=(a + da / 2, b / 2), xytext=(a + 0.8, b / 2 - 0.2), fontsize=14,
            va="center", arrowprops=dict(arrowstyle="->", color="black"))
ax.annotate("面積 $a\\Delta b$", xy=(a / 2, b + db / 2), xytext=(a / 2 + 0.6, b + 0.9), fontsize=14,
            va="center", arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(-0.8, a + 2.6)
ax.set_ylim(-0.6, b + 1.2)
save(fig)
