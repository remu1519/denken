from figlib import plot, save
import matplotlib.patches as pa

fig, ax = plot(5.0, 3.4)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis("off")
# p 形基板
ax.add_patch(pa.Rectangle((0.5, 0.5), 9, 3.5, fill=False, lw=1.6))
ax.text(5, 1.0, "p 形基板", ha="center", fontsize=13)
# n 形のソースとドレーン
for x in (0.8, 7.2):
    ax.add_patch(pa.Rectangle((x, 2.8), 2.0, 1.2, facecolor="0.8", edgecolor="black", lw=1.4))
    ax.text(x + 1.0, 3.25, "n", ha="center", fontsize=14)
ax.text(1.8, 4.3, "S", ha="center", fontsize=14)
ax.text(8.2, 4.3, "D", ha="center", fontsize=14)
# 酸化膜とゲート
ax.add_patch(pa.Rectangle((2.8, 4.0), 4.4, 0.4, facecolor="white", edgecolor="black", lw=1.2))
ax.add_patch(pa.Rectangle((2.8, 4.4), 4.4, 0.6, facecolor="0.3", edgecolor="black", lw=1.2))
ax.text(5, 5.3, "ゲート  $+$", ha="center", fontsize=13)
# 引き寄せた電子
for x in [3.1 + 0.42 * i for i in range(10)]:
    ax.text(x, 3.6, "−", ha="center", va="center", fontsize=13)
ax.annotate("引き寄せた電子の通り道", xy=(5, 3.45), xytext=(5, 2.0),
            ha="center", fontsize=11, arrowprops=dict(arrowstyle="->", color="black"))
save(fig)
