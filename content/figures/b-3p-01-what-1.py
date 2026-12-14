from figlib import plot, save
import numpy as np

fig, ax = plot(6.0, 3.4)
t = np.linspace(0, 360, 721)
r = np.radians
styles = [("-", "a相"), ("--", "b相"), (":", "c相")]
for k, (ls, name) in enumerate(styles):
    ax.plot(t, np.sin(r(t - 120 * k)), color="black", ls=ls, lw=2, label=name)

ax.axhline(0, color="black", lw=0.8)
ax.axvline(90, color="black", lw=1.0, ls="-.", alpha=0.6)
ax.plot([90], [1], "o", color="black")
ax.plot([90], [-0.5], "o", color="black")
ax.text(97, 1.02, "$+1$", fontsize=13, va="bottom")
ax.annotate("$-\\frac{1}{2}$ が2つ", xy=(90, -0.5), xytext=(100, -1.22), fontsize=14, va="center",
            arrowprops=dict(arrowstyle="-", color="black", lw=1))
ax.set_xlim(0, 360)
ax.set_ylim(-1.35, 1.45)
ax.set_xticks([0, 120, 240, 360])
ax.set_xticklabels(["0°", "120°", "240°", "360°"])
ax.set_yticks([-1, 0, 1])
ax.set_xlabel("$\\omega t$")
ax.legend(loc="upper right", ncol=3, frameon=False, fontsize=12, bbox_to_anchor=(1.0, 1.2))
save(fig)
