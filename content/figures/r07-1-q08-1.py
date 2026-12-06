from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
th = np.linspace(0, np.pi, 300)
ax.plot(th, np.sqrt(2) * np.sin(th), color="black", lw=2)
ax.plot([0, np.pi], [1, 1], color="black", lw=0.9, ls="--")
ax.plot([np.pi / 4, np.pi / 4], [0, 1], color="black", lw=0.9, ls=":")
ax.plot(np.pi / 4, 1, "o", color="black", ms=6)
ax.annotate("初めて 4 A", xy=(np.pi / 4, 1), xytext=(0.95, 0.45),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.set_xlim(0, np.pi)
ax.set_ylim(0, 1.6)
ax.set_xticks([0, np.pi / 4, np.pi / 2, np.pi])
ax.set_xticklabels(["0", "$\\pi/4$", "$\\pi/2$", "$\\pi$"])
ax.set_yticks([0, 1, np.sqrt(2)])
ax.set_yticklabels(["0", "4", "$4\\sqrt{2}$"])
ax.set_xlabel("位相 $120\\pi t$ [rad]")
ax.set_ylabel("電流 $i$ [A]")
save(fig)
