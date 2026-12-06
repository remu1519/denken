from figlib import plot, save
import numpy as np

fig, ax = plot(5.0, 3.4)
T = np.linspace(0, 10, 200)

# 金属: 温度とともにゆるやかに増える
metal = 0.3 + 0.08 * T
ax.plot(T, metal, color="black", lw=2)
ax.text(10.2, metal[-1], "金属", va="center", fontsize=13)

# 真性半導体: 温度とともに急に減る。値そのものは金属よりずっと大きい
semi = 2.0 + 3.2 * np.exp(-0.45 * T)
ax.plot(T, semi, color="black", lw=2, ls="--")
ax.text(10.2, semi[-1], "真性半導体", va="center", fontsize=13)

ax.set_xlim(0, 13.5)
ax.set_ylim(0, 5.6)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("温度 →")
ax.set_ylabel("抵抗率 →")
save(fig)
