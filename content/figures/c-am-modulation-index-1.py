from figlib import plot, save
import numpy as np

fig, ax = plot(5.4, 3.6)
t = np.linspace(0, 1.5, 600)
env = 1 + 0.5 * np.sin(2 * np.pi * t)
ax.plot(t, env, color="black", lw=2.2)
ax.plot([0, 1.5], [1.0, 1.0], color="black", lw=0.9, ls="--")
ax.plot([0, 1.5], [1.5, 1.5], color="black", lw=0.6, ls=":")
ax.plot([0, 1.5], [0.5, 0.5], color="black", lw=0.6, ls=":")
ax.annotate("", xy=(0.25, 1.0), xytext=(0.25, 1.5),
            arrowprops=dict(arrowstyle="<->", lw=1.4))
ax.annotate("", xy=(0.75, 1.0), xytext=(0.75, 0.5),
            arrowprops=dict(arrowstyle="<->", lw=1.4))
ax.text(0.04, 1.2, "$mA$", fontsize=14)
ax.text(0.81, 0.7, "$mA$", fontsize=14)
ax.text(1.55, 1.5, "$A_{\\max}=A+mA$", fontsize=12, va="center")
ax.text(1.55, 1.0, "$A$", fontsize=13, va="center")
ax.text(1.55, 0.5, "$A_{\\min}=A-mA$", fontsize=12, va="center")
ax.set_xlim(0, 2.3)
ax.set_ylim(0, 1.8)
ax.set_xticks([])
ax.set_yticks([0])
ax.set_xlabel("時間")
ax.set_ylabel("包絡線の高さ")
save(fig)
