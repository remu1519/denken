from figlib import save
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(2, 1, figsize=(5.0, 4.2), sharex=True)
t = np.linspace(0, 2, 400)
i = np.sin(2 * np.pi * t)
for ax, y, title, avg in [
    (axes[0], i, "可動コイル形: トルク ∝ $i$", 0.0),
    (axes[1], i ** 2, "電流力計形: トルク ∝ $i^2$", 0.5),
]:
    ax.plot(t, y, color="black", lw=1.8)
    ax.fill_between(t, 0, y, color="0.85")
    ax.axhline(0, color="black", lw=0.8)
    ax.axhline(avg, color="black", lw=1.4, ls="--")
    ax.text(2.03, avg, "平均", va="center", fontsize=11)
    ax.set_title(title, fontsize=12, loc="left")
    ax.set_ylim(-1.2, 1.2)
    ax.set_yticks([])
    ax.set_xlim(0, 2)
axes[1].set_xticks([])
axes[1].set_xlabel("時間")
fig.tight_layout()
save(fig)
