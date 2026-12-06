from figlib import plot, save
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.4))
arrow = dict(arrowstyle="-|>", lw=2.0, color="black", mutation_scale=16)
th = np.linspace(0, 2 * np.pi, 300)


def ring(ax, title, sign, total):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot(1.25 * np.cos(th), 1.25 * np.sin(th), color="black", lw=1.4)
    ax.plot(0.75 * np.cos(th), 0.75 * np.sin(th), color="black", lw=1.4)
    # コイル1(左)、コイル2(右)
    for x, name in [(-1.0, "コイル1"), (1.0, "コイル2")]:
        ax.fill([x - 0.32, x + 0.32, x + 0.32, x - 0.32], [-0.22, -0.22, 0.22, 0.22],
                color="0.6", lw=0)
        ax.text(x * 1.4, 0, name, ha="right" if x < 0 else "left", va="center", fontsize=11)
    # コイル1の磁束: 時計回り(上半分を右向き)
    ax.annotate("", xy=(0.35, 1.0), xytext=(-0.35, 1.0), arrowprops=arrow)
    ax.text(0, 1.45, "$\\Phi_1$", ha="center", fontsize=14)
    # コイル2の磁束
    if sign > 0:
        ax.annotate("", xy=(0.35, -1.0), xytext=(-0.35, -1.0),
                    arrowprops=dict(arrow, ls="--"))
        ax.text(0, -1.55, "$\\Phi_2$ 同じ向き", ha="center", va="top", fontsize=12)
    else:
        ax.annotate("", xy=(-0.35, -1.0), xytext=(0.35, -1.0),
                    arrowprops=dict(arrow, ls="--"))
        ax.text(0, -1.55, "$\\Phi_2$ 逆向き", ha="center", va="top", fontsize=12)
    ax.set_title(title, fontsize=13)
    ax.text(0, -2.2, total, ha="center", va="top", fontsize=14)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.8, 1.8)


ring(axes[0], "和動: 強め合う", 1, "$2L + 2M$")
ring(axes[1], "差動: 打ち消し合う", -1, "$2L - 2M$")
save(fig)
