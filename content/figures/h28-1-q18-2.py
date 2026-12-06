from figlib import plot, save
import numpy as np

fig, ax = plot(5.6, 3.6)
t = np.linspace(0, 1, 8000)
fc = 40
env = 1 + 0.5 * np.sin(2 * np.pi * t)
v = env * np.sin(2 * np.pi * fc * t)
ax.plot(t, np.clip(v, 0, None), color="black", lw=0.4)
out = np.zeros_like(t)
dt = t[1] - t[0]
tau = 0.1
y = 0.0
for i, vi in enumerate(v):
    y = vi if vi > y else y * np.exp(-dt / tau)
    out[i] = y
ax.plot(t, out, color="black", lw=2.2)
ax.text(0.03, 1.66, "太線：出力は包絡線をなぞる", fontsize=12)
ax.text(0.03, 0.1, "細線：ダイオードを通った半波", fontsize=12,
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.8)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("時間")
ax.set_ylabel("電圧")
save(fig)
