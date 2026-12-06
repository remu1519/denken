from figlib import plot, save
import numpy as np

# 自己インダクタンスは巻数の2乗に比例する
fig, ax = plot(4.6, 3.8)
x = np.linspace(0, 3.4, 200)
ax.plot(x, x**2, color="black", lw=2)
for xv, yv in [(1, 1), (3, 9)]:
    ax.plot([xv, xv], [0, yv], color="black", ls=":", lw=1.2)
    ax.plot([0, xv], [yv, yv], color="black", ls=":", lw=1.2)
    ax.plot(xv, yv, "o", color="black", ms=7)
ax.text(1.5, 0.4, "コイル1  $N$, $L$", fontsize=12, va="bottom")
ax.text(1.6, 9.4, "コイル2  $3N$, $9L$", fontsize=12, va="bottom")
ax.set_xticks([1, 3])
ax.set_xticklabels(["$N$", "$3N$"], fontsize=13)
ax.set_yticks([1, 9])
ax.set_yticklabels(["$L$", "$9L$"], fontsize=13)
ax.set_xlim(0, 3.5)
ax.set_ylim(0, 11.5)
ax.set_xlabel("巻数", fontsize=13)
ax.set_ylabel("自己インダクタンス", fontsize=13)
ax.text(0.3, 6.5, "$L \\propto N^2$", fontsize=15)
save(fig)
