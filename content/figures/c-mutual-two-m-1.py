from figlib import plot, save

fig, ax = plot(5.0, 3.4)
ax.set_aspect("equal")
ax.axis("off")
# 2x2 の表: 行 = 磁束を受けるコイル、列 = 磁束を作る電流
cells = {(0, 0): ("$L_1 I$", "0.85"), (1, 1): ("$L_2 I$", "0.85"),
         (1, 0): ("$M I$", "0.6"), (0, 1): ("$M I$", "0.6")}
for (c, r), (txt, shade) in cells.items():
    x, y = c * 1.6, -r * 1.0
    ax.fill([x, x + 1.6, x + 1.6, x], [y, y, y + 1.0, y + 1.0], color=shade,
            ec="black", lw=1.2)
    ax.text(x + 0.8, y + 0.5, txt, ha="center", va="center", fontsize=16)
ax.text(0.8, 1.15, "電流1 が作る", ha="center", va="bottom", fontsize=12)
ax.text(2.4, 1.15, "電流2 が作る", ha="center", va="bottom", fontsize=12)
ax.text(-0.15, 0.5, "コイル1 を貫く", ha="right", va="center", fontsize=12)
ax.text(-0.15, -0.5, "コイル2 を貫く", ha="right", va="center", fontsize=12)
ax.text(1.6, -1.3, "4 マス合計 $(L_1 + L_2 + 2M)\\,I$", ha="center", va="top", fontsize=13)
ax.set_xlim(-2.4, 3.4)
ax.set_ylim(-2.0, 1.7)
save(fig)
