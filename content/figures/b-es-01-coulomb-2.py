from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
r = np.linspace(0.75, 4.2, 200)
ax.plot(r, 1 / r**2, color="black", lw=2)
pts = [(1, 1.0, "$F$"), (2, 0.25, "$F/4$"), (3, 1 / 9, "$F/9$")]
for x, y, lab in pts:
    ax.plot([x], [y], "o", color="black", ms=6)
    ax.plot([x, x], [0, y], color="black", lw=0.8, ls=":")
    ax.text(x + 0.12, y + 0.06, lab, fontsize=15, va="bottom")
ax.set_xlim(0, 4.3)
ax.set_ylim(0, 1.6)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(["$r$", "$2r$", "$3r$"], fontsize=14)
ax.set_yticks([])
ax.set_xlabel("電荷の間の距離", fontsize=13)
ax.set_ylabel("力の大きさ", fontsize=13)
save(fig)
