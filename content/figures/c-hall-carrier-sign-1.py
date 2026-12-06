from figlib import save
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

fig, ax = plt.subplots(figsize=(4.6, 3.6))
ax.add_patch(Rectangle((-1.5, -1.1), 3, 2.2, fill=False, lw=1.6, ec="black"))
for y in [-0.7, 0, 0.7]:
    ax.text(-1.3, y, "+", ha="center", va="center", fontsize=15)
    ax.text(1.3, y, "−", ha="center", va="center", fontsize=15)
ax.add_patch(Circle((0, 0), 0.2, fc="white", ec="black", lw=1.4))
ax.text(0, -0.02, "+", ha="center", va="center", fontsize=14)
ax.annotate("", xy=(-0.95, 0), xytext=(-0.22, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=3))
ax.annotate("", xy=(0.95, 0), xytext=(0.22, 0),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=3, ls="--"))
ax.text(-0.6, 0.18, "$qvB$", ha="center", fontsize=14)
ax.text(0.6, 0.18, "$qE$", ha="center", fontsize=14)
ax.text(0, -1.45, "たまった電荷の電界が磁界の力を打ち消す", ha="center", fontsize=11)
ax.set_xlim(-1.7, 1.7)
ax.set_ylim(-1.7, 1.3)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
