from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
th = np.linspace(0, 2 * np.pi, 400)
s2 = np.sin(th) ** 2
ax.fill_between(th, s2, 0.5, where=s2 > 0.5, color="black", alpha=0.25, lw=0)
ax.fill_between(th, s2, 0.5, where=s2 < 0.5, color="black", alpha=0.08, lw=0)
ax.plot(th, s2, color="black", lw=2)
ax.plot([0, 2 * np.pi], [0.5, 0.5], color="black", lw=1.2, ls="--")
ax.text(np.pi - 0.6, 0.56, "平均 1/2", fontsize=12)
ax.text(np.pi / 2 - 0.35, 0.75, "山", fontsize=12)
ax.text(np.pi - 0.15, 0.28, "谷", fontsize=12)
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(0, 1.15)
ax.set_xticks([0, np.pi, 2 * np.pi])
ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
ax.set_yticks([0, 0.5, 1])
ax.set_yticklabels(["0", "1/2", "1"])
ax.set_xlabel("位相 $\\omega t$")
ax.set_ylabel("$\\sin^2 \\omega t$")
save(fig)
