from figlib import plot, save
import numpy as np

# 環状鉄心と、磁路に沿った一周の積分路
fig, ax = plot(4.6, 4.2)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 400)
ro, ri, rm = 1.0, 0.7, 0.85
ax.fill(np.r_[ro * np.cos(th), ri * np.cos(th[::-1])], np.r_[ro * np.sin(th), ri * np.sin(th[::-1])],
        color="0.85", lw=0)
ax.plot(ro * np.cos(th), ro * np.sin(th), color="black", lw=1.2)
ax.plot(ri * np.cos(th), ri * np.sin(th), color="black", lw=1.2)
ax.plot(rm * np.cos(th), rm * np.sin(th), color="black", lw=1.2, ls="--")
# 巻線: 左側に数本
for a in np.linspace(np.pi * 0.78, np.pi * 1.22, 5):
    ax.plot([0.67 * np.cos(a), 1.08 * np.cos(a)], [0.67 * np.sin(a), 1.08 * np.sin(a)], color="black", lw=2.2)
# H の矢印を数か所
for a in [np.pi * 0.25, np.pi * 0.5, -np.pi * 0.25, -np.pi * 0.5, 0.0]:
    x, y = rm * np.cos(a), rm * np.sin(a)
    dx, dy = -np.sin(a) * 0.22, np.cos(a) * 0.22
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
ax.text(-1.55, 0, "$N$ 回巻", fontsize=13, ha="center", va="center")
ax.text(0, -1.12, "磁路のどこでも同じ $H$", fontsize=13, ha="center", va="top")
ax.text(0.05, 0, r"$H \times l = NI$", fontsize=14, ha="center", va="center")
ax.text(0.78, 0.92, "一周 $l$", fontsize=13, ha="left")
ax.set_xlim(-1.9, 1.5)
ax.set_ylim(-1.4, 1.2)
save(fig)
