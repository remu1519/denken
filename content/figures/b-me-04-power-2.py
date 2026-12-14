from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(6.6, 4.4)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.0, 9.6)
ax.set_ylim(-1.0, 5.2)

lw = 1.6
k = dict(color="black", lw=lw)
ya, yc, yb = 4.0, 2.0, 0.0

for y, n in [(ya, "a"), (yc, "c"), (yb, "b")]:
    ax.text(-0.2, y, n, ha="right", va="center", fontsize=15)
    ax.plot(0, y, "o", color="black", ms=5)

# a 線: W1 の電流コイル
ax.plot([0, 1.4], [ya, ya], **k)
ax.add_patch(mp.Rectangle((1.4, ya - 0.25), 1.4, 0.5, fill=False, **k))
ax.text(2.1, ya + 0.4, "$W_1$ の電流コイル", ha="center", va="bottom", fontsize=12)
ax.plot([2.8, 7.6], [ya, ya], **k)

# b 線: W2 の電流コイル
ax.plot([0, 1.4], [yb, yb], **k)
ax.add_patch(mp.Rectangle((1.4, yb - 0.25), 1.4, 0.5, fill=False, **k))
ax.text(2.1, yb - 0.4, "$W_2$ の電流コイル", ha="center", va="top", fontsize=12)
ax.plot([2.8, 7.6], [yb, yb], **k)

# c 線: コイルなし
ax.plot([0, 7.6], [yc, yc], **k)

# 電圧コイル a-c と b-c
x = 4.0
for y0, lab in [(ya, "$W_1$ の電圧コイル"), (yb, "$W_2$ の電圧コイル")]:
    ax.plot(x, y0, "o", color="black", ms=5)
    ax.plot(x, yc, "o", color="black", ms=5)
    lo, hi = sorted([y0, yc])
    ax.plot([x, x], [lo, lo + 0.35], **k)
    ax.add_patch(mp.Rectangle((x - 0.22, lo + 0.35), 0.44, 1.3, fill=False, **k))
    ax.plot([x, x], [lo + 1.65, hi], **k)
    ax.text(x + 0.4, (lo + hi) / 2, lab, ha="left", va="center", fontsize=12)

# 負荷
ax.add_patch(mp.Rectangle((7.6, -0.4), 1.4, 4.8, fill=False, **k))
ax.text(8.3, 2.0, "三相\n負荷", ha="center", va="center", fontsize=13)
save(fig)
