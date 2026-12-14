from figlib import save
import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 600)
cases = [
    (np.sin(t), np.sin(t), "同じ周波数\n位相差 0"),
    (np.sin(t), np.cos(t), "同じ周波数\n位相差 90°"),
    (np.sin(t), np.sin(2 * t), "縦が横の2倍の周波数\n上の辺に2点、横の辺に1点"),
]
fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.0))
for ax, (x, y, title) in zip(axes, cases):
    ax.plot(x, y, color="black", lw=2)
    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ["top", "right", "left", "bottom"]:
        ax.spines[s].set_visible(True)
        ax.spines[s].set_linewidth(0.8)
    ax.set_xlabel(title, fontsize=11)
axes[0].set_ylabel("縦  電圧 $v_y$")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.text(0.5, 0.91, "横  電圧 $v_x$", ha="center", fontsize=12)
save(fig)
