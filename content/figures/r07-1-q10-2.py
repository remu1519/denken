from figlib import plot, save
import numpy as np

fig, ax = plot()
t = np.linspace(0, 8, 400)
iL = 1 - np.exp(-t)
iC = np.exp(-t / 2)
ax.plot(t, iL, color="black", ls="--", lw=1.5)
ax.plot(t, iC, color="black", ls=":", lw=1.8)
ax.plot(t, iL + iC, color="black", lw=3)
ax.axhline(1, color="gray", lw=0.8)
ax.text(5.2, 0.86, "$i_L = 1 - e^{-t}$", fontsize=14)
ax.text(4.3, 0.25, "$i_C = e^{-t/2}$", fontsize=14)
ax.text(1.6, 1.33, "$i_S = i_L + i_C$", fontsize=14)
ax.set_xlim(0, 8)
ax.set_ylim(0, 1.5)
ax.set_xlabel("$t$ [s]")
ax.set_ylabel("電流 [A]")
save(fig)
