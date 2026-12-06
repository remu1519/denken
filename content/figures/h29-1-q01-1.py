from figlib import plot, save
from matplotlib.patches import Circle
import numpy as np

fig, ax = plot(5.0, 3.8)
ax.set_aspect("equal")
ax.axis("off")
x = np.linspace(-3, 3, 300)
y = np.linspace(-2.2, 2.2, 240)
X, Y = np.meshgrid(x, y)


def field(q, x0):
    dx, dy = X - x0, Y
    r3 = (dx**2 + dy**2) ** 1.5 + 1e-9
    return q * dx / r3, q * dy / r3


E1 = field(1, -1.2)
E2 = field(-1, 1.2)
Ex, Ey = E1[0] + E2[0], E1[1] + E2[1]
seeds = np.array([[-1.2 + 0.3 * np.cos(a), 0.3 * np.sin(a)]
                  for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)])
ax.streamplot(X, Y, Ex, Ey, start_points=seeds, color="black", linewidth=1.0,
              arrowsize=1.3, broken_streamlines=False)
for x0, s in [(-1.2, "+"), (1.2, "−")]:
    ax.add_patch(Circle((x0, 0), 0.22, fc="white", ec="black", lw=1.5, zorder=5))
    ax.text(x0, 0, s, ha="center", va="center", fontsize=16, zorder=6)
ax.text(-1.2, -2.7, "正から出る", ha="center", fontsize=13)
ax.text(1.2, -2.7, "負へ入る", ha="center", fontsize=13)
ax.set_xlim(-3, 3)
ax.set_ylim(-2.9, 2.2)
save(fig)
