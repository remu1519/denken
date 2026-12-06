from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.8)
v = np.linspace(1.2, 10, 50)
for ib, i0 in [(20, 1.6), (40, 3.6), (60, 5.6)]:
    lw = 2.6 if ib == 40 else 1.2
    ax.plot(v, i0 + 0.1 * (v - 2), color="black", lw=lw)
    ax.text(10.2, i0 + (1.2 if ib == 40 else 0.8), f"{ib} μA", fontsize=12, va="center")
ax.axvline(6, color="black", ls=":", lw=1.2)
for y in [2, 4, 6]:
    ax.plot([6], [y], "ko", ms=6)
ax.plot([2, 10, 10], [3.6, 3.6, 4.4], color="black", ls="--", lw=1.2)
ax.text(4.0, 3.05, "8 V", fontsize=12, ha="center")
ax.text(10.2, 3.75, "0.8 mA", fontsize=12, va="center")
ax.text(6.2, 6.8, "$V_{CE}$ = 6 V", fontsize=12)
ax.set_xlim(0, 12.5)
ax.set_ylim(0, 7.5)
ax.set_xticks([0, 2, 6, 10])
ax.set_yticks([0, 2, 4, 6])
ax.set_xlabel("$V_{CE}$ [V]")
ax.set_ylabel("$I_C$ [mA]")
save(fig)
