from figlib import plot, save
import numpy as np

fig, ax = plot(4.6, 4.0)
Bs, Hc, w = 1.0, 1.0, 1.0
H = np.linspace(-3.5, 3.5, 300)
up = Bs * np.tanh((H + Hc) / w)
lo = Bs * np.tanh((H - Hc) / w)
ax.fill_between(H, lo, up, color="0.85")
ax.plot(H, up, color="black", lw=1.8)
ax.plot(H, lo, color="black", lw=1.8)
ax.axhline(0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8)
Br = Bs * np.tanh(Hc / w)
ax.plot([0], [Br], "o", color="black", ms=6)
ax.plot([-Hc], [0], "o", color="black", ms=6)
ax.text(-3.4, 1.0, "残留磁気 $B_r$", fontsize=13)
ax.annotate("", xy=(-0.08, Br), xytext=(-1.6, 0.98),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(-3.4, 0.3, "保磁力 $H_c$", fontsize=13)
ax.annotate("", xy=(-Hc - 0.08, 0.04), xytext=(-2.2, 0.25),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
ax.text(1.2, -0.3, "面積 = 1周の損失", fontsize=12)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-1.3, 1.4)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("磁界の強さ $H$ [A/m]")
ax.set_ylabel("磁束密度 $B$ [T]")
save(fig)
