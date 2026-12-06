from figlib import plot, save
import numpy as np

# 並列 LC の枝電流: コイル側 ∝ 1/ωL、コンデンサ側 ∝ ωC。交点が共振
fig, ax = plot(5.0, 3.6)
w = np.linspace(0.15, 3, 400)
ax.plot(w, 1 / w, color="black", lw=2, ls="--")
ax.plot(w, w, color="black", lw=2)
ax.plot([1], [1], "o", color="black", ms=7)
ax.fill_between(w, 1 / w, w, where=w < 1, color="0.85")
ax.fill_between(w, 1 / w, w, where=w > 1, color="0.6", alpha=0.6)
ax.text(2.35, 2.55, "コンデンサ側\n$\\omega C V$", fontsize=11, ha="center")
ax.text(0.55, 2.7, "コイル側\n$V/\\omega L$", fontsize=11, ha="left")
ax.text(0.45, 1.0, "コイル勝ち", fontsize=11, ha="center")
ax.text(2.2, 0.95, "コンデンサ勝ち", fontsize=11, ha="center")
ax.text(1.0, 0.3, "共振 $\\omega_0$", fontsize=11, ha="center")
ax.set_xlim(0, 3)
ax.set_ylim(0, 3.4)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("角周波数 $\\omega$")
ax.set_ylabel("枝の電流の大きさ")
save(fig)
