from figlib import plot, save

# 図1 と図2 のインピーダンス三角形。リアクタンス X は共通、抵抗だけ 11 Ω 伸びる
R, X = 179 / 22, (100 - (179 / 22) ** 2) ** 0.5
fig, ax = plot(5.0, 3.4)
# 図1: 細い破線
ax.plot([0, R, R], [0, 0, X], color="black", lw=1.4, ls="--")
ax.plot([0, R], [0, X], color="black", lw=1.4, ls="--")
# 図2: 太線
ax.plot([0, R + 11, R + 11], [0, 0, X], color="black", lw=2.6)
ax.plot([0, R + 11], [0, X], color="black", lw=2.6)
ax.plot([R, R], [-0.25, 0.25], color="black", lw=1.4)
ax.plot([R + 10.6, R + 10.6, R + 11], [0, 0.4, 0.4], color="black", lw=1)
ax.text(R / 2, -0.85, "$R$", ha="center", fontsize=15)
ax.text(R + 5.5, -0.85, "11 Ω", ha="center", fontsize=14)
ax.text(R + 11.3, X / 2, "$X$", ha="left", va="center", fontsize=15)
ax.text(R, X + 0.4, "図1: $Z$ = 10 Ω", ha="center", fontsize=13)
ax.text(14.2, 2.2, "図2: $Z$ = 20 Ω", ha="center", fontsize=13)
ax.set_xlim(-0.5, 21.5)
ax.set_ylim(-1.4, 7.4)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
