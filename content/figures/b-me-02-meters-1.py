from figlib import plot, save
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 1, figsize=(5.6, 4.6), sharex=True)
t = np.linspace(0, 2, 400)
i = np.sin(2 * np.pi * t)

panels = [
    (axes[0], i, "可動コイル形  力 ∝ $i$", "平均 0", 0.0),
    (axes[1], i ** 2, "可動鉄片形  力 ∝ $i^2$", "平均はプラス", 0.5),
]
for ax, y, title, avg_label, avg in panels:
    ax.plot(t, y, color="black", lw=2.0)
    ax.axhline(0, color="black", lw=1.0)
    ax.axhline(avg, color="black", lw=1.6, ls="--")
    ax.text(2.04, avg, avg_label, va="center", ha="left", fontsize=13)
    ax.set_title(title, loc="left", fontsize=14)
    ax.set_ylim(-1.25, 1.25)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks([])
    ax.set_xlim(0, 2)

axes[1].text(1.0, -0.65, "時間 →", ha="center", fontsize=13)
fig.subplots_adjust(hspace=0.45)
save(fig)
