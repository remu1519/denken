from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.6)
# 極板 A (上) と B (下)
ax.plot([0, 4], [3, 3], color="black", lw=4)
ax.plot([0, 4], [0, 0], color="black", lw=4)
ax.text(4.15, 3, "A  $+V$", va="center", fontsize=14)
ax.text(4.15, 0, "B  0 V", va="center", fontsize=14)
# 電気力線: 垂直、等間隔
for x in [0.5, 1.25, 2.0, 2.75, 3.5]:
    ax.annotate("", xy=(x, 0.08), xytext=(x, 2.92),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4))
# 等電位線: 平行、等間隔
for y, lab in [(0.75, "$\\frac{1}{4}V$"), (1.5, "$\\frac{1}{2}V$"), (2.25, "$\\frac{3}{4}V$")]:
    ax.plot([0, 4], [y, y], color="black", lw=1.0, ls="--")
    ax.text(4.15, y, lab, va="center", fontsize=13)
ax.annotate("電気力線", xy=(0.5, 1.88), xytext=(-0.25, 1.88), ha="right", va="center",
            fontsize=12, arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
ax.text(-0.1, 0.75, "等電位線", ha="right", va="center", fontsize=12)
ax.set_xlim(-1.4, 5.0)
ax.set_ylim(-0.3, 3.3)
ax.axis("off")
save(fig)
