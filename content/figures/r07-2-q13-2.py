from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 3.6)
r = 0.3  # C1/C0 を誇張して描く
ws, wp = 1.0, np.sqrt(1 + r)


def X(w):
    xs = w - 1 / w
    return xs / (1 - w * xs / r)


for a, b in [(0.4, wp - 0.004), (wp + 0.004, 1.6)]:
    w = np.linspace(a, b, 600)
    ax.plot(w, X(w), color="black", lw=2)
ax.fill_between([ws, wp], -6, 6, color="0.85")
ax.axhline(0, color="black", lw=0.9)
ax.set_ylim(-6, 6)
ax.set_xlim(0.4, 1.6)
ax.set_xticks([ws, wp])
ax.set_xticklabels(["$f_s$", "$f_p$"])
ax.set_yticks([])
ax.set_xlabel("周波数")
ax.set_ylabel("リアクタンス")
ax.text(0.45, 1.0, "誘導性 ↑", fontsize=12)
ax.text(0.45, -1.8, "容量性 ↓", fontsize=12)
ax.annotate("コイルとして働く帯", xy=(1.07, 3.5), xytext=(1.2, 4.4), fontsize=12,
            arrowprops=dict(arrowstyle="->", color="black"))
save(fig)
