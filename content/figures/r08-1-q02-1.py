from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
r = np.linspace(0.3, 3.5, 300)
ax.plot(r, 1 / r, color="black", lw=1.2)


def seg(r1, r2, x_arrow, name, value):
    rr = np.linspace(r1, r2, 50)
    ax.plot(rr, 1 / rr, color="black", lw=3.2)
    v1, v2 = 1 / r1, 1 / r2
    ax.plot([r1, x_arrow], [v1, v1], color="black", lw=0.8, ls=":")
    ax.plot([r2, x_arrow], [v2, v2], color="black", lw=0.8, ls=":")
    ax.annotate("", xy=(x_arrow, v2), xytext=(x_arrow, v1),
                arrowprops=dict(arrowstyle="|-|, widthA=0.3, widthB=0.3", color="black", lw=1.2))
    ax.text(x_arrow + 0.08, (v1 + v2) / 2, f"{name}  {value}", va="center", fontsize=13)


seg(0.5, 1.5, 1.9, "(c)", "$\\frac{4}{3}$")
seg(2.0, 3.0, 3.75, "(a)", "$\\frac{1}{6}$")
ax.set_xlim(0, 4.8)
ax.set_ylim(0, 2.3)
ax.set_xticks([0.5, 1.5, 2, 3])
ax.set_xticklabels(["0.5", "1.5", "2", "3"])
ax.set_yticks([])
ax.set_xlabel("点P からの距離 $r$ [m]")
ax.set_ylabel("電位  $V \\propto 1/r$")
save(fig)
