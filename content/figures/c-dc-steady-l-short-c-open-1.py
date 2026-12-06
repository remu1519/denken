from figlib import plot, save
import numpy as np

fig, ax = plot()
t = np.linspace(0, 5, 200)
ax.plot(t, 1 - np.exp(-t), color="black", linewidth=2.5)
ax.plot(t, np.exp(-t), color="black", linewidth=2, linestyle="--")
ax.text(3.2, 0.78, "電流 $i$", fontsize=14)
ax.text(1.3, 0.38, "電圧 $v_L = L\\frac{di}{dt}$", fontsize=14)
ax.annotate("定常: 傾き 0 → $v_L = 0$", xy=(4.6, 0.02), xytext=(2.3, 0.18),
            arrowprops=dict(arrowstyle="->", color="black"), fontsize=13)
ax.set_xlim(0, 5)
ax.set_ylim(0, 1.1)
ax.set_xlabel("時間")
ax.set_yticks([])
ax.set_xticks([])
save(fig)
