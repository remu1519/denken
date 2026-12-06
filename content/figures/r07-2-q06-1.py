from figlib import plot, save
import numpy as np

fig, ax = plot()
r = np.linspace(0, 0.4, 50)
ax.plot(r, 3 * (r + 2.25), color="black", linewidth=2)
ax.plot(r, 2 * (r + 3.45), color="black", linewidth=2, linestyle="--")
ax.text(0.33, 3 * (0.33 + 2.25) + 0.05, "$E = 3(r + 2.25)$", ha="right", va="bottom", fontsize=13)
ax.text(0.39, 7.35, "$E = 2(r + 3.45)$", ha="right", va="top", fontsize=13)
ax.plot([0.15], [7.2], "o", color="black", markersize=8)
ax.plot([0.15, 0.15], [6.6, 7.2], ":", color="black")
ax.plot([0, 0.15], [7.2, 7.2], ":", color="black")
ax.annotate("r = 0.15 Ω, E = 7.2 V", (0.15, 7.2), xytext=(0.02, 7.45), fontsize=13)
ax.set_xlim(0, 0.4)
ax.set_ylim(6.6, 8.0)
ax.set_xlabel("内部抵抗 $r$ [Ω]")
ax.set_ylabel("起電力 $E$ [V]")
save(fig)
