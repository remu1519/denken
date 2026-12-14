from figlib import plot, save

fig, ax = plot(6.0, 3.6)
ax.axis("off")
ax.set_xlim(-2.2, 10.8)
ax.set_ylim(-2.2, 14.5)

# 一周の電位の変化: 出発 0 V → 電池で 12 V → 抵抗で -4 V → 抵抗で -8 V → 0 V
xs = [0, 1, 2.5, 4.5, 6.0, 8.0, 9.5]
ys = [0, 12, 12, 8, 8, 0, 0]
ax.plot(xs, ys, color="black", lw=2.2)
ax.plot([-0.5, 10.2], [0, 0], color="black", lw=0.8, ls="--")

ax.text(0.3, 6, "電池で\n上る\n+12 [V]", ha="right", va="center", fontsize=13)
ax.text(3.8, 10.4, "抵抗で下る\n−4 [V]", ha="left", va="bottom", fontsize=13)
ax.text(7.3, 4.4, "抵抗で下る\n−8 [V]", ha="left", va="bottom", fontsize=13)
ax.text(0, -0.7, "出発", ha="center", va="top", fontsize=13)
ax.text(9.5, -0.7, "一周して戻る", ha="center", va="top", fontsize=13)
ax.text(-2.0, 14.0, "電位", ha="left", va="top", fontsize=13)
save(fig)
