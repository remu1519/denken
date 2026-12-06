from figlib import plot, save

fig, ax = plot(5.0, 3.0)
ax.axis("off")
for x0, h, lab in [(0, 1, "間隔 $d$"), (3, 3, "間隔 $3d$")]:
    ax.plot([x0, x0 + 2], [h, h], color="black", lw=4)
    for xi in [x0 + 0.2, x0 + 0.6, x0 + 1.0, x0 + 1.4, x0 + 1.8]:
        ax.annotate("", xy=(xi, 0.05), xytext=(xi, h - 0.05),
                    arrowprops=dict(arrowstyle="->", color="black", lw=1))
    ax.text(x0 + 1, h + 0.2, lab, ha="center", fontsize=13)
ax.plot([-0.3, 5.3], [0, 0], color="black", lw=3)
ax.text(2.5, -0.5, "床　電気力線の本数は同じ、長さだけ 3 倍", ha="center", fontsize=12)
ax.set_xlim(-0.4, 5.4)
ax.set_ylim(-0.8, 3.6)
save(fig)
