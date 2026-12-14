from figlib import plot, save
import matplotlib.patches as mp
import numpy as np

fig, ax = plot(8.4, 3.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.4, 17.4)
ax.set_ylim(-1.2, 5.6)

L = 7.0   # チャネルの長さ
H = 3.0   # チャネルの太さ
G = 0.7   # p形ゲートの厚さ
GX0, GX1 = 2.0, 5.0  # ゲートの左右


def panel(x0, dep, title, vg):
    # n形の棒
    ax.add_patch(mp.Rectangle((x0, 0), L, H, fill=False, color="black", lw=1.6))
    # 上下の p 形ゲート
    for y in (H, -G):
        ax.add_patch(mp.Rectangle((x0 + GX0, y), GX1 - GX0, G, fill=False,
                                  color="black", lw=1.6))
        ax.text(x0 + (GX0 + GX1) / 2, y + G / 2, "p", ha="center", va="center", fontsize=12)
    # 空乏層。ゲートの下にふくらむ
    xs = np.linspace(x0 + GX0 - 0.3, x0 + GX1 + 0.3, 80)
    t = (xs - (x0 + GX0 - 0.3)) / (GX1 - GX0 + 0.6)
    d = dep * np.sin(np.pi * t) ** 0.6
    ax.fill_between(xs, H - d, H, facecolor="none", edgecolor="black", hatch="///", lw=1.0)
    ax.fill_between(xs, 0, d, facecolor="none", edgecolor="black", hatch="///", lw=1.0)
    # 電子の流れ
    ax.annotate("", xy=(x0 + L - 0.3, H / 2), xytext=(x0 + 0.3, H / 2),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=3.0 if dep < 1 else 1.2))
    ax.text(x0 + L - 0.8, H - 0.5, "n", ha="center", va="center", fontsize=13)
    ax.text(x0 - 0.2, H / 2, "S", ha="right", va="center", fontsize=14)
    ax.text(x0 + L + 0.2, H / 2, "D", ha="left", va="center", fontsize=14)
    ax.text(x0 + (GX0 + GX1) / 2, H + G + 0.2, "G  " + vg, ha="center", va="bottom", fontsize=13)
    ax.text(x0 + L / 2, -G - 0.3, title, ha="center", va="top", fontsize=13)


panel(0.0, 0.6, "通り道が太い", "0 V")
panel(9.5, 1.25, "通り道が細る", "負の電圧")
ax.annotate("空乏層", xy=(9.5 + 4.4, 2.4), xytext=(9.5 + 5.8, 4.9),
            ha="left", va="center", fontsize=12,
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
save(fig)
