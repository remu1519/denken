from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.8)
v = np.linspace(0, 12, 300)
for ib, ic in [(2, 0.5), (4, 1.0), (6, 1.5), (8, 2.0), (10, 2.5)]:
    lw = 2.4 if ib == 6 else 1.0
    ax.plot(v, ic * (1 - np.exp(-v / 0.12)), color="black", lw=lw)
    ax.text(12.2, ic, f"{ib} μA", va="center", fontsize=12,
            fontweight="bold" if ib == 6 else "normal")
ax.plot([0, 9], [3, 0], color="black", lw=1.8, ls="--")
ax.plot([4.5], [1.5], "ko", ms=8)
ax.plot([4.5, 4.5], [0, 1.5], color="black", lw=0.8, ls=":")
ax.annotate("動作点\n$V_{CE}$ = 4.5 V, $I_C$ = 1.5 mA", xy=(4.5, 1.5), xytext=(5.6, 2.6),
            fontsize=12, arrowprops=dict(arrowstyle="->", color="black"))
ax.text(0.2, 3.05, "$V_{CC}/R_L$ = 3 mA", fontsize=12, va="bottom")
ax.text(9.3, 0.12, "$V_{CC}$ = 9 V", fontsize=12, ha="left", va="bottom")
ax.set_xlim(0, 14)
ax.set_ylim(0, 3.6)
ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
ax.set_yticks([0, 1, 2, 3])
ax.set_xlabel("$V_{CE}$ [V]")
ax.set_ylabel("$I_C$ [mA]")
save(fig)
