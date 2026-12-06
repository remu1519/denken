from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
# B at (-1,0), A at (2,0); circles r_A = k r_B
th = np.linspace(0, 2 * np.pi, 300)
xa, xb = 2.0, -1.0
for k, ls in [(2, "-"), (3, "--"), (6, ":")]:
    # |P-A|^2 = k^2 |P-B|^2  -> center c, radius R
    c = (k**2 * xb - xa) / (k**2 - 1)
    R = k * abs(xa - xb) / abs(k**2 - 1)
    ax.plot(c + R * np.cos(th), R * np.sin(th), color="black", ls=ls,
            lw=2.2 if k == 2 else 1.3)
    ax.text(c, R + 0.12, f"{k:g} 倍", ha="center", fontsize=12)
ax.axvline(0.5, color="black", lw=1.3, ls="-.")
ax.text(0.6, 2.6, "同じ距離は直線", fontsize=12)
ax.text(-4.9, -2.9, "$r_A$ が $r_B$ の何倍か", fontsize=12)
ax.axhline(0, color="black", lw=0.8)
ax.plot([xb, xa], [0, 0], "o", color="black", ms=8)
ax.text(xb + 0.05, -0.5, "B", ha="center", fontsize=13)
ax.text(xa, -0.45, "A", ha="center", fontsize=13)
ax.set_xlim(-5, 3)
ax.set_ylim(-3, 3.1)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
