from figlib import plot, save
import numpy as np

fig, ax = plot(5.8, 4.0)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlim(0, 13.5)
ax.set_ylim(0, 6.2)

v = np.linspace(0, 12.5, 300)
for k, ib in enumerate((10, 20, 30, 40), start=1):
    ic = k * 1.2 * (1 - np.exp(-v / 0.35)) + 0.03 * k * v
    ax.plot(v, ic, color="black", lw=1.6)
    ax.text(12.6, ic[-1], f"$I_B$ = {ib} μA", ha="left", va="center", fontsize=11)

# 負荷線 VCC = 12, VCC/RC = 5.4
ax.plot([0, 12], [5.4, 0], color="black", lw=2.2, ls="--")
ax.text(12, -0.15, "$V_{CC}$", ha="center", va="top", fontsize=13)
ax.text(-0.2, 5.4, "$\\frac{V_{CC}}{R_C}$", ha="right", va="center", fontsize=15)
ax.text(3.2, 4.6, "負荷線", ha="left", va="bottom", fontsize=13)

# 動作点 IB = 20 μA の曲線との交点
k = 2
f = lambda x: k * 1.2 * (1 - np.exp(-x / 0.35)) + 0.03 * k * x - (5.4 - 0.45 * x)
xs = np.linspace(0.1, 12, 20000)
x0 = xs[np.argmin(np.abs(f(xs)))]
y0 = 5.4 - 0.45 * x0
ax.plot([x0], [y0], "o", color="black", ms=8)
ax.text(x0 + 0.3, y0 + 0.3, "動作点", ha="left", va="bottom", fontsize=13)
ax.plot([x0, x0], [0, y0], color="black", lw=0.8, ls=":")
ax.plot([0, x0], [y0, y0], color="black", lw=0.8, ls=":")

ax.text(13.5, 0.15, "$V_{CE}$", ha="right", va="bottom", fontsize=13)
ax.text(0.2, 6.2, "$I_C$", ha="left", va="top", fontsize=13)
save(fig)
