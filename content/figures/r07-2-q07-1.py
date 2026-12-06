from figlib import plot, save
import numpy as np

fig, ax = plot()
x = np.linspace(0, 4, 100)
ax.plot(x, 90 + 16 * x, color="black", linewidth=2, label="条件1  $90 + 16R_x$")
ax.plot(x, 70 + 73 / 3 * x, color="black", linestyle="--", linewidth=2, label="条件2  $70 + 24.3R_x$")
ax.plot([2.4], [128.4], "o", color="black")
ax.vlines(2.4, 60, 128.4, color="black", linestyle=":", linewidth=1)
ax.annotate("$R_x$ = 2.4 Ω", (2.4, 128.4), xytext=(0.5, 150), fontsize=14,
            arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xlim(0, 4)
ax.set_ylim(60, 180)
ax.set_xlabel("$R_x$ [Ω]")
ax.set_ylabel("$E / I$ [Ω]")
ax.legend(loc="lower right", frameon=False)
save(fig)
