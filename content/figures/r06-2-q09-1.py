from figlib import plot, save

# 50 Hz と 60 Hz のインピーダンス三角形。抵抗は共通、容量性リアクタンスだけ縮む
fig, ax = plot(4.8, 3.9)
arrow = dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=18)
ax.annotate("", xy=(4, 0), xytext=(0, 0), arrowprops=arrow)
# 50 Hz
ax.plot([4, 4], [0, -3], color="black", lw=1.4, ls="--")
ax.plot([0, 4], [0, -3], color="black", lw=1.4, ls="--")
# 60 Hz
ax.plot([4, 4], [0, -2.5], color="black", lw=2.6)
ax.plot([0, 4], [0, -2.5], color="black", lw=2.6)
ax.plot([3.75, 3.75, 4], [0, -0.25, -0.25], color="black", lw=1)
ax.text(2.0, 0.25, "$R$ = 4 Ω", ha="center", fontsize=14)
ax.text(4.15, -1.25, "60 Hz: $X_C$ = 2.5 Ω", ha="left", va="center", fontsize=13)
ax.text(4.15, -2.85, "50 Hz: $X_C$ = 3 Ω", ha="left", va="center", fontsize=13)
ax.text(1.0, -1.65, "$Z$ = 5 Ω", ha="right", fontsize=13)
ax.text(1.75, -0.7,"$Z$ ≈ 4.72 Ω", ha="left", fontsize=13)
ax.set_xlim(-0.6, 7.6)
ax.set_ylim(-3.4, 0.7)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
