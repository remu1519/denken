from figlib import plot, save
import numpy as np

# 減衰振動する RLC 放電: C = L = 1, R = 0.4, V = 1
C, L, R, V = 1.0, 1.0, 0.4, 1.0
a = R / (2 * L)
w = np.sqrt(1 / (L * C) - a**2)
t = np.linspace(0, 22, 2000)
q = C * V * np.exp(-a * t) * (np.cos(w * t) + (a / w) * np.sin(w * t))
i = -np.gradient(q, t)
WC = q**2 / (2 * C)
WL = L * i**2 / 2
WR = 0.5 * C * V**2 - WC - WL

fig, ax = plot(5.6, 3.8)
ax.plot(t, WC, color="black", lw=1.4, label="$C$ の静電エネルギー")
ax.plot(t, WL, color="black", lw=1.4, ls=":", label="$L$ の磁気エネルギー")
ax.plot(t, WR, color="black", lw=2.6, label="$R$ で消えた熱の合計")
ax.axhline(0.5, color="black", lw=0.8, ls="--")
ax.text(22, 0.52, "$\\frac{1}{2}CV^2$", ha="right", va="bottom", fontsize=15)
ax.set_xlim(0, 22)
ax.set_ylim(0, 0.62)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間 $t$")
ax.set_ylabel("エネルギー")
ax.legend(loc="center right", frameon=False, fontsize=11)
save(fig)
