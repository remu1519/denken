from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.8)
v = np.linspace(0, 6, 300)
for ib, ic in [(2, 0.5), (4, 1.0), (6, 1.5), (8, 2.0), (10, 2.5)]:
    ax.plot(v, ic * (1 - np.exp(-v / 0.08)), color="black", lw=1.0)
    ax.text(6.1, ic, f"{ib} μA", va="center", fontsize=12)
ax.plot(v, 1.2 * (1 - np.exp(-v / 0.08)), color="black", lw=2.2, ls=":")
ax.text(0.6, 1.27, "$I_B$ = 4.8 μA", va="bottom", fontsize=12, fontweight="bold")
ax.plot([0, 5], [3, 0], color="black", lw=1.8, ls="--")
ax.plot([3], [1.2], "ko", ms=8)
ax.plot([3, 3], [0, 1.2], color="black", lw=0.8, ls=":")
ax.annotate("動作点\n$V_{CE}$ = 3 V, $I_C$ = 1.2 mA", xy=(3, 1.2), xytext=(3.3, 2.7),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black"))
ax.text(0.15, 3.05, "$V_{CC}/R_L$ = 3 mA", fontsize=12, va="bottom")
ax.text(5.05, 0.08, "$V_{CC}$ = 5 V", fontsize=12, ha="left", va="bottom")
ax.set_xlim(0, 7.2)
ax.set_ylim(0, 3.6)
ax.set_xticks([0, 1, 2, 3, 4, 5, 6])
ax.set_yticks([0, 1, 2, 3])
ax.set_xlabel("$V_{CE}$ [V]")
ax.set_ylabel("$I_C$ [mA]")
save(fig)
