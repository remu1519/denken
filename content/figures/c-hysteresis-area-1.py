from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
H = np.linspace(-3.5, 3.5, 300)
for Hc, w, ls in [(1.6, 0.8, "-"), (0.25, 0.6, "--")]:
    ax.plot(H, np.tanh((H + Hc) / w), color="black", lw=1.8, ls=ls)
    ax.plot(H, np.tanh((H - Hc) / w), color="black", lw=1.8, ls=ls)
ax.fill_between(H, np.tanh((H - 0.25) / 0.6), np.tanh((H + 0.25) / 0.6), color="0.75")
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
ax.text(1.75, -0.75,"永久磁石向き\n面積大", fontsize=12)
ax.text(-3.4, 0.5, "鉄心向き\n面積小", fontsize=12)
ax.annotate("", xy=(-0.35, 0.25), xytext=(-2.2, 0.5),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-1.2, 1.2)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("$H$")
ax.set_ylabel("$B$")
save(fig)
