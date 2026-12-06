from figlib import plot, save
import numpy as np

# 枝電流は3本とも大きさ 20 A。線電流はそのベクトル和なので大きさがばらける
fig, ax = plot(5.2, 5.2)
ax.set_aspect("equal")
th = np.linspace(0, 2 * np.pi, 300)
ax.plot(20 * np.cos(th), 20 * np.sin(th), color="black", lw=0.8, ls=":")
kw = dict(head_width=1.2, head_length=1.8, length_includes_head=True, color="black")
for x, y, s, tx, ty in [
    (12, -16, "$I_{ab}$", 6, -21.5),
    (16, 12, "$I_{bc}$", 17, 14.5),
    (16, -12, "$I_{ac}$", 21, -9),
]:
    ax.arrow(0, 0, x, y, lw=1.0, ls="--", **kw)
    ax.text(tx, ty, s, fontsize=13, ha="center")
for x, y, s, tx, ty in [
    (28, -28, "$I_a = 28\\sqrt{2} \\fallingdotseq 39.6$", 25, -33),
    (4, 28, "$I_b = 20\\sqrt{2} \\fallingdotseq 28.3$", 5, 31),
    (-32, 0, "$I_c = 32$", -24, 2.5),
]:
    ax.arrow(0, 0, x, y, lw=2.4, **kw)
    ax.text(tx, ty, s, fontsize=13, ha="center")
ax.text(-15, -17, "破線は枝電流\n大きさはどれも 20 A", fontsize=11, ha="center")
ax.axhline(0, color="black", lw=0.5)
ax.axvline(0, color="black", lw=0.5)
ax.set_xlim(-36, 40)
ax.set_ylim(-37, 36)
ax.axis("off")
save(fig)
