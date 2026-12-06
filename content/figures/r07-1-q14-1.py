from figlib import plot, save
from matplotlib.patches import Polygon

fig, ax = plot(6.0, 3.6)
# 斜めに見た面 S
face = Polygon([[1.0, 0.6], [3.4, 0.6], [4.0, 1.6], [1.6, 1.6]], closed=True,
               facecolor="0.85", edgecolor="black", lw=1.6)
ax.add_patch(face)
xs = [1.6, 2.2, 2.8, 3.4]
for x in xs:
    ax.annotate("", xy=(x, 2.7), xytext=(x - 0.1, -0.1),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.text(4.1, 0.75, "面積 $S$ [m²]", fontsize=13, va="center")
ax.text(-1.6, 2.3, "磁束 $\\Phi$ [Wb]\n= 矢印の総本数", fontsize=13, va="center")
ax.text(2.0, -0.55, "磁束密度 $B=\\Phi/S$ [T] = [Wb/m²]", fontsize=13, ha="center")
ax.set_xlim(-1.7, 5.4)
ax.set_ylim(-0.8, 3.0)
ax.axis("off")
save(fig)
