from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 2.6)
xa, xb, xc = 0.0, 3.0, 1.243
for x, name, q in [(xa, "A", "+2"), (xb, "B", "+4"), (xc, "C", "+4")]:
    ax.add_patch(mp.Circle((x, 0), 0.16, fill=False, lw=1.6, color="black"))
    ax.text(x, 0.3, name + " " + q, ha="center", fontsize=12)
ax.annotate("", xy=(xc + 0.75, 0), xytext=(xc + 0.18, 0),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="black"))
ax.annotate("", xy=(xc - 0.75, 0), xytext=(xc - 0.18, 0),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="black"))
ax.text(xc + 0.5, -0.32, "A から", ha="center", fontsize=11)
ax.text(xc - 0.5, -0.32, "B から", ha="center", fontsize=11)
y = -0.8
both = "<" + "->"
ax.annotate("", xy=(xa, y), xytext=(xc, y), arrowprops=dict(arrowstyle=both, lw=1.0))
ax.annotate("", xy=(xc, y), xytext=(xb, y), arrowprops=dict(arrowstyle=both, lw=1.0))
ax.text((xa + xc) / 2, y - 0.3, "$x$", ha="center", fontsize=14)
ax.text((xc + xb) / 2, y - 0.3, "$0.3 - x$", ha="center", fontsize=14)
ax.set_xlim(-0.4, 3.4)
ax.set_ylim(-1.3, 0.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
