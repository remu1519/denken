from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.8)
t = np.linspace(0, 2, 3000)
env = 1 + 0.5 * np.sin(2 * np.pi * t)
ax.plot(t, env * np.sin(2 * np.pi * 20 * t), color="black", lw=0.7)
ax.plot(t, env, color="black", lw=2.2)
ax.plot(t, -env, color="black", lw=2.2)
for y in [1.5, 1.0, 0.5]:
    ax.plot([0, 2.0], [y, y], color="black", lw=0.8, ls="--")
ax.plot([0, 2.0], [0, 0], color="black", lw=0.6)
ax.annotate("", xy=(0.25, 1.0), xytext=(0.25, 1.5),
            arrowprops=dict(arrowstyle="<->", lw=1.4))
ax.text(0.31, 1.17, "$ma$", fontsize=14,
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(2.06, 1.5, "最大 $\\frac{3}{2}a$", fontsize=12, va="center")
ax.text(2.06, 1.0, "搬送波 $a$", fontsize=12, va="center")
ax.text(2.06, 0.5, "最小 $\\frac{1}{2}a$", fontsize=12, va="center")
ax.set_xlim(0, 2.75)
ax.set_ylim(-1.7, 1.8)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間")
ax.set_ylabel("振幅")
save(fig)
