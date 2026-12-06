from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
E, r = 9, 0.1
i = np.linspace(0, 90, 10)
ax.plot(i, E - r * i, color="black", lw=1.2, ls="--")
ax.plot(i, E - r / 4 * i, color="black", lw=2.4)
ax.text(50, 2.0, "1 個", fontsize=13)
ax.text(55, 8.1,"4 個並列", fontsize=13)
ax.plot([0], [9], "ko")
ax.text(3, 9.5, "$E$ = 9 V は同じ", fontsize=13)
ax.set_xlim(0, 95)
ax.set_ylim(0, 10.5)
ax.set_xlabel("取り出す電流 $I$ [A]")
ax.set_ylabel("端子電圧 $V$ [V]")
save(fig)
