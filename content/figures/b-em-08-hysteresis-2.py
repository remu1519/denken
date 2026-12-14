from figlib import plot, save
import numpy as np

fig, ax = plot(5.2, 4.2)
Bs, a, Hc, Hm = 1.5, 0.8, 1.0, 4.0
H = np.linspace(-Hm, Hm, 300)
up = Bs * np.tanh((H - Hc) / a)     # 行き: H を増やす
down = Bs * np.tanh((H + Hc) / a)   # 帰り: H を減らす
ax.plot(H, up, color="black", lw=2.0)
ax.plot(H, down, color="black", lw=2.0)
ax.fill_between(H, up, down, color="0.88", lw=0)
ax.axhline(0, color="black", lw=1.0)
ax.axvline(0, color="black", lw=1.0)
ax.annotate("", xy=(1.6, Bs * np.tanh(0.6 / a)), xytext=(1.2, Bs * np.tanh(0.2 / a)),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))
ax.annotate("", xy=(-1.6, -Bs * np.tanh(0.6 / a)), xytext=(-1.2, -Bs * np.tanh(0.2 / a)),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=16))
Br = Bs * np.tanh(Hc / a)
ax.plot([0], [Br], "o", color="black", ms=6)
ax.plot([-Hc], [0], "o", color="black", ms=6)
ax.annotate("残留磁気 $B_r$", xy=(0, Br), xytext=(-4.1, 1.6), fontsize=13, va="center",
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
ax.annotate("保磁力 $H_c$", xy=(-Hc, 0), xytext=(-4.1, 0.55), fontsize=13,
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
ax.text(0.1, 1.95, "$B$", ha="left", va="top", fontsize=14)
ax.text(4.3, -0.08, "$H$", ha="left", va="top", fontsize=14)
ax.text(1.9, -0.75, "面積が\n1周の損失", ha="left", va="center", fontsize=13)
ax.annotate("", xy=(0.3, -0.45), xytext=(1.85, -0.7),
            arrowprops=dict(arrowstyle="-", color="black", lw=0.8))
ax.set_xlim(-4.4, 4.6)
ax.set_ylim(-2.0, 2.0)
ax.axis("off")
save(fig)
