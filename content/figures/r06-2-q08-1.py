from figlib import plot, save
import numpy as np

# e1 を基準 (横軸) に、e2 は π/2 進んで √3 倍。和は長さ 2、角度 π/3
fig, ax = plot(5.0, 5.0)
ax.set_aspect("equal")
s3 = np.sqrt(3)
kw = dict(head_width=0.07, head_length=0.1, length_includes_head=True, color="black")
ax.arrow(0, 0, 1, 0, lw=1.6, **kw)
ax.text(0.5, -0.2, "$E_1 = E$", fontsize=14, ha="center")
ax.arrow(1, 0, 0, s3, lw=1.6, ls="--", **kw)
ax.text(1.08, s3 / 2, "$E_2 = \\sqrt{3}E$\n$\\pi/2$ 進み", fontsize=13, ha="left", va="center")
ax.arrow(0, 0, 1, s3, lw=2.6, **kw)
ax.text(0.22, 1.05, "$V = 2E$", fontsize=14, ha="center")
a = np.linspace(0, np.pi / 3, 50)
ax.plot(0.32 * np.cos(a), 0.32 * np.sin(a), color="black", lw=1)
ax.text(0.42, 0.2, "$\\pi/3$", fontsize=13)
ax.set_xlim(-0.3, 2.0)
ax.set_ylim(-0.4, 1.95)
ax.axis("off")
save(fig)
