from figlib import plot, save

fig, ax = plot(5.0, 3.6)
ax.set_axis_off()
ax.set_xlim(0, 10)
ax.set_ylim(-0.4, 7.0)
ax.set_aspect("equal")

k = dict(color="black", lw=1.8)
L, R = 3.2, 6.8
# 2枚の板
ax.plot([L, L], [3.0, 6.6], color="black", lw=4)
ax.plot([R, R], [3.0, 6.6], color="black", lw=4)
# 向かい合う面にたまる電荷
for y in (3.4, 4.1, 4.8, 5.5, 6.2):
    ax.text(L + 0.45, y, "+", fontsize=16, ha="center", va="center")
    ax.text(R - 0.45, y, "−", fontsize=16, ha="center", va="center")
ax.text(L - 0.4, 4.8, "$+Q$", fontsize=16, ha="right", va="center")
ax.text(R + 0.4, 4.8, "$-Q$", fontsize=16, ha="left", va="center")
# 導線と電池 (長い線が正極)
ax.plot([L, L, 4.6], [3.0, 1.2, 1.2], **k)
ax.plot([R, R, 5.4], [3.0, 1.2, 1.2], **k)
ax.plot([4.6, 4.6], [0.5, 1.9], color="black", lw=1.8)
ax.plot([5.4, 5.4], [0.85, 1.55], color="black", lw=4)
ax.text(4.25, 1.75, "+", fontsize=14, ha="center", va="center")
ax.text(5.0, 0.0, "電池  $V$", fontsize=14, ha="center", va="center")
save(fig)
