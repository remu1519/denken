from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.4, 3.8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.6, 9.0)
ax.set_ylim(-0.6, 4.6)

lw = 1.6
k = dict(color="black", lw=lw)
top, bot = 3.0, 0.0

# 電源
ax.add_patch(mp.Circle((0, 1.5), 0.5, fill=False, **k))
ax.text(0, 1.5, "~", ha="center", va="center", fontsize=20)
ax.text(-0.7, 1.5, "電源", ha="right", va="center", fontsize=13)
ax.plot([0, 0], [2.0, top], **k)
ax.plot([0, 0], [1.0, bot], **k)

# 上の線と電流コイル
ax.plot([0, 2.0], [top, top], **k)
ax.add_patch(mp.Rectangle((2.0, top - 0.25), 1.6, 0.5, fill=False, **k))
ax.text(2.8, top + 0.4, "電流コイル", ha="center", va="bottom", fontsize=13)
ax.text(2.8, top + 0.95, "負荷と直列", ha="center", va="bottom", fontsize=12)
ax.plot([3.6, 7.5], [top, top], **k)
ax.plot(4.6, top, "o", color="black", ms=5)

# 電圧コイル
ax.plot([4.6, 4.6], [top, 2.3], **k)
ax.add_patch(mp.Rectangle((4.35, 0.7), 0.5, 1.6, fill=False, **k))
ax.plot([4.6, 4.6], [0.7, bot], **k)
ax.plot(4.6, bot, "o", color="black", ms=5)
ax.text(4.1, 1.75, "電圧コイル", ha="right", va="center", fontsize=13)
ax.text(4.1, 1.2, "負荷と並列", ha="right", va="center", fontsize=12)

# 負荷
ax.plot([7.5, 7.5], [top, 2.3], **k)
ax.add_patch(mp.Rectangle((6.95, 0.7), 1.1, 1.6, fill=False, **k))
ax.text(7.5, 1.5, "負荷", ha="center", va="center", fontsize=13)
ax.plot([7.5, 7.5], [0.7, bot], **k)
ax.plot([0, 7.5], [bot, bot], **k)

# 電流の向きと電圧
arrow = dict(arrowstyle="-|>", mutation_scale=16, lw=1.4, color="black")
ax.add_patch(mp.FancyArrowPatch((0.4, top + 0.3), (1.6, top + 0.3), **arrow))
ax.text(1.0, top + 0.45, "$I$", ha="center", va="bottom", fontsize=14)
ax.add_patch(mp.FancyArrowPatch((6.0, 0.6), (6.0, 2.4), **arrow))
ax.text(6.2, 1.5, "$V$", ha="left", va="center", fontsize=14)
save(fig)
