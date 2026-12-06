from figlib import plot, save
import numpy as np

fig, ax = plot()
x = np.linspace(-0.3, 0.3, 400)
y = np.clip(1e5 * x * 1e-3, -12, 12)
ax.plot(x, y, color="black", lw=2)
ax.axhline(0, color="black", lw=0.6)
ax.axvline(0, color="black", lw=0.6)
ax.axvspan(-0.12, 0.12, color="black", alpha=0.12)
ax.set_xlabel("入力端子間の電圧 [mV]")
ax.set_ylabel("出力電圧 [V]")
ax.set_xlim(-0.3, 0.3)
ax.set_ylim(-14, 14)
ax.text(0.13, -8, "±0.12 mV で\n出力は ±12 V", fontsize=13)
save(fig)
