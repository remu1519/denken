from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
a = np.array([1, 10, 100, 1000])
ax.plot(a, 20 * np.log10(a), color="black", lw=2, marker="o", ms=7, label="電圧比 → $20\\log_{10}$")
ax.plot(a, 10 * np.log10(a), color="black", lw=1.4, ls="--", marker="s", ms=6, label="電力比 → $10\\log_{10}$")
ax.set_xscale("log")
ax.set_xticks(a)
ax.set_xticklabels(["1", "10", "100", "1000"])
ax.set_yticks([0, 10, 20, 30, 40, 50, 60])
ax.minorticks_off()
ax.set_xlabel("倍率")
ax.set_ylabel("dB")
ax.annotate("100 倍 = 40 dB", xy=(100, 40), xytext=(1.3, 52), fontsize=13,
            arrowprops=dict(arrowstyle="->", color="black"))
ax.legend(frameon=False, fontsize=12, loc="lower right")
ax.set_ylim(-3, 65)
save(fig)
