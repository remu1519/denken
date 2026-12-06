from figlib import plot, save
import numpy as np

# 電源電圧 Ea、Y 換算の相電圧、線電流 I1、相電流 Iab のベクトル図
fig, ax = plot(5.6, 4.4)
ax.axis("off")


def arrow(r, deg, lw=2.0, ls="-"):
    t = np.deg2rad(deg)
    x, y = r * np.cos(t), r * np.sin(t)
    ax.annotate("", xy=(x, y), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=lw,
                                linestyle=ls, mutation_scale=16))
    return x, y


x, y = arrow(3.0, 0, lw=2.6)
ax.text(x + 0.1, y + 0.15, "$\\dot{E}_a = \\dot{V}_{ab}$", fontsize=14)
x, y = arrow(3.0 / np.sqrt(3), -30, ls="--")
ax.text(x + 0.12, y + 0.2, "Y 換算の相電圧\n$\\dfrac{200}{\\sqrt{3}}\\angle -\\dfrac{\\pi}{6}$",
        fontsize=12, va="center")
x, y = arrow(2.4, -60, lw=2.6)
ax.text(x + 0.1, y - 0.15, "$\\dot{I}_1$", fontsize=15)
x, y = arrow(2.4 / np.sqrt(3), -30, lw=3.6)
ax.text(x - 0.15, y - 0.5, "$\\dot{I}_{ab}$", fontsize=15)

# 角度の弧
th = np.deg2rad(np.linspace(-30, 0, 20))
ax.plot(0.7 * np.cos(th), 0.7 * np.sin(th), color="black", lw=1)
ax.text(0.78, -0.3, "$\\dfrac{\\pi}{6}$", fontsize=13)
th = np.deg2rad(np.linspace(-60, -30, 20))
ax.plot(0.45 * np.cos(th), 0.45 * np.sin(th), color="black", lw=1)
ax.text(0.5, -0.66, "$\\dfrac{\\pi}{6}$", fontsize=13)

ax.set_xlim(-0.3, 4.6)
ax.set_ylim(-2.4, 0.6)
ax.set_aspect("equal")
save(fig)
