from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(7.6, 4.2)
ax.set_aspect("equal")
ax.axis("off")

r3 = 3 ** 0.5
S = 2.2  # 線間電圧 V と線電流 I を表す長さ
lw = 1.6


def rect(x0, w, h, title, wlab, hlab):
    ax.add_patch(mp.Rectangle((x0, 0), w, h, fill=False, color="black", lw=lw, hatch="//"))
    ax.text(x0 + w / 2, -0.5, wlab, ha="center", va="center", fontsize=15)
    ax.text(x0 - 0.15, h / 2, hlab, ha="right", va="center", fontsize=15)
    ax.text(x0 + w / 2, S + 0.45, title, ha="center", va="center", fontsize=14)


# Y: 相電圧 V/√3、相電流 I
rect(1.2, S / r3, S, "Y結線の1相", r"$\dfrac{V}{\sqrt{3}}$", "$I$")
# Δ: 相電圧 V、相電流 I/√3
rect(5.0, S, S / r3, "Δ結線の1相", "$V$", r"$\dfrac{I}{\sqrt{3}}$")

ax.text(3.65, 0.9, "=", ha="center", va="center", fontsize=24)
ax.text(4.1, -1.25, "横が電圧、縦が電流、面積が1相の電力。どちらも $\\dfrac{VI}{\\sqrt{3}}$",
        ha="center", va="center", fontsize=12)

ax.set_xlim(-0.2, 7.6)
ax.set_ylim(-1.4, 3.1)
save(fig)
