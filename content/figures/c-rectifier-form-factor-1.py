from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
th = np.linspace(0, 2 * np.pi, 400)
y = np.abs(np.sin(th))
ax.fill_between(th, 0, y, color="black", alpha=0.12, lw=0)
ax.plot(th, y, color="black", lw=2)
avg = 2 / np.pi
rms = 1 / np.sqrt(2)
ax.plot([0, 2 * np.pi], [avg, avg], color="black", lw=1.4, ls="--")
ax.plot([0, 2 * np.pi], [rms, rms], color="black", lw=1.4, ls=":")
ax.text(2 * np.pi + 0.1, avg - 0.03, "平均 0.637", va="center", fontsize=11)
ax.text(2 * np.pi + 0.1, rms + 0.04, "実効 0.707", va="center", fontsize=11)
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(0, 1.15)
ax.set_xticks([0, np.pi, 2 * np.pi])
ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
ax.set_yticks([0, 1])
ax.set_xlabel("位相 $\\omega t$")
ax.set_ylabel("$|\\sin \\omega t|$")
save(fig)
