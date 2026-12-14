from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(7.6, 3.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-0.3, 12.3)
ax.set_ylim(-1.7, 4.4)

# 外枠
ax.add_patch(mp.Rectangle((0, 0), 12, 3, fill=False, color="black", lw=1.6))
# 空乏層
ax.add_patch(mp.Rectangle((4.8, 0), 2.4, 3, fill=False, color="black", lw=1.2, ls="--"))

# p側の正孔 白丸
for x in (0.7, 1.9, 3.1, 4.1):
    for y in (0.6, 1.5, 2.4):
        xx = x + (0.4 if y == 1.5 else 0)
        if xx > 4.3:
            continue
        ax.add_patch(mp.Circle((xx, y), 0.2, fill=False, color="black", lw=1.4))
# n側の電子 黒丸
for x in (7.6, 8.6, 9.8, 11.0):
    for y in (0.6, 1.5, 2.4):
        xx = x + (0.4 if y == 1.5 else 0)
        if xx > 11.6:
            continue
        ax.add_patch(mp.Circle((xx, y), 0.18, color="black"))

ax.text(2.4, 3.3, "p形", ha="center", va="bottom", fontsize=15)
ax.text(9.6, 3.3, "n形", ha="center", va="bottom", fontsize=15)
ax.text(6.0, 3.3, "空乏層", ha="center", va="bottom", fontsize=14)
ax.text(6.0, 1.5, "動ける\n粒が\nない", ha="center", va="center", fontsize=12)

# 凡例
ax.add_patch(mp.Circle((0.5, -1.0), 0.2, fill=False, color="black", lw=1.4))
ax.text(0.9, -1.0, "正孔", ha="left", va="center", fontsize=12)
ax.add_patch(mp.Circle((2.9, -1.0), 0.18, color="black"))
ax.text(3.3, -1.0, "電子", ha="left", va="center", fontsize=12)
ax.text(5.4, -1.0, "境目で出会って打ち消し合う", ha="left", va="center", fontsize=12)
save(fig)
