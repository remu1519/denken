from figlib import plot, save
from matplotlib.patches import Rectangle

# 幅 = 容量、高さ = 電圧、面積 = 電荷。A: C, V  B: 2C, V  C: C/2, 2V
fig, ax = plot(5.6, 3.6)
caps = [("A", 1.0, 1.0), ("B", 2.0, 1.0), ("C", 0.5, 2.0)]
x = 0.0
gap = 0.35
v_after = 8 / 7
for name, c, v in caps:
    ax.add_patch(Rectangle((x, 0), c, v, facecolor="0.8", edgecolor="black", lw=1.4))
    ax.text(x + c / 2, -0.08, name, ha="center", va="top", fontsize=13)
    x += c + gap
ax.plot([-0.2, x - gap + 0.2], [v_after, v_after], color="black", ls="--", lw=1.6)
ax.text(x - gap + 0.3, v_after, "つないだ後\n$8V/7$", va="center", fontsize=12)
ax.text(0.5, 0.5, "$CV$", ha="center", va="center", fontsize=12)
ax.text(1.35 + 1.0, 0.5, "$2CV$", ha="center", va="center", fontsize=12)
ax.text(1.35 + 2.35 + 0.25, 1.6, "$CV$", ha="center", va="center", fontsize=12)
ax.set_xlim(-0.3, 6.4)
ax.set_ylim(0, 2.3)
ax.set_xticks([])
ax.set_yticks([1, 2])
ax.set_yticklabels(["$V$", "$2V$"])
ax.set_ylabel("電圧")
ax.set_title("幅が容量、面積が電荷", fontsize=13)
save(fig)
