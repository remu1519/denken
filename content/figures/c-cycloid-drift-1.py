from figlib import plot, save
import numpy as np
from matplotlib.patches import Circle

fig, ax = plot(5.6, 3.4)
r = 1.0
t = np.linspace(0, 4 * np.pi, 400)
ax.plot([-0.3, 13], [0, 0], color="black", lw=2.0)
ax.plot(r * (t - np.sin(t)), r * (1 - np.cos(t)), color="black", lw=1.6)
for c in [np.pi * 0.6, np.pi * 2.6]:
    ax.add_patch(Circle((c, r), r, fill=False, ls="--", lw=1.1, ec="black"))
    ax.plot(c, r, "o", color="black", ms=3)
    p = (c - np.sin(c / r), 1 - np.cos(c / r))
    ax.plot(*p, "o", color="black", ms=7)
ax.annotate("", xy=(4.6, 2.75), xytext=(1.6, 2.75),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.text(1.6, 2.9, "中心が速さ $E/B$ で進む", fontsize=12, va="bottom")
ax.annotate("", xy=(3 * np.pi, 2), xytext=(3 * np.pi, 0),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1.1))
ax.text(3 * np.pi + 0.2, 1.0, "$2r$", fontsize=13, va="center")
ax.text(0, -0.25, "P", ha="center", va="top", fontsize=13)
ax.set_xlim(-0.4, 12.8)
ax.set_ylim(-0.6, 3.6)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
