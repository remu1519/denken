from figlib import plot, save

fig, ax = plot(5.2, 3.8)
o = (0, 0)
arrows = [
    ((0, 1.6), "親指 = 導体の動き $v$", (0.12, 1.65), "left"),
    ((1.9, 0), "人差し指 = 磁界 $B$", (1.95, 0.15), "right"),
    ((-1.25, -1.0), "中指 = 起電力 $e$", (-1.35, -1.35), "left"),
]
for (x, y), text, (tx, ty), ha in arrows:
    ax.annotate("", xy=(x, y), xytext=o,
                arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=18))
    ax.text(tx, ty, text, fontsize=13, ha=ha if ha != "right" else "right")
ax.text(0.9, -1.0, "右手の法則", fontsize=13)
ax.set_xlim(-1.9, 2.2)
ax.set_ylim(-1.6, 1.9)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
