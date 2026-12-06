from figlib import plot, save

fig, ax = plot(5.0, 3.6)
names = ["電位 $V$", "電界 $E$", "電束密度 $D$", "電気力線", "容量 $C$"]
vals = [0.5, 0.5, 1.0, 0.5, 2.0]
texts = ["1/2 倍", "1/2 倍", "変わらない", "1/2 倍", "2 倍"]
y = list(range(len(names)))[::-1]
ax.barh(y, vals, color=["0.85"] * 4 + ["0.4"], edgecolor="black", height=0.6)
for yi, v, s in zip(y, vals, texts):
    ax.text(v + 0.05, yi, s, va="center", fontsize=13)
ax.axvline(1.0, color="black", ls=":", lw=1.0)
ax.set_yticks(y)
ax.set_yticklabels(names)
ax.set_xlim(0, 2.8)
ax.set_xticks([0, 1, 2])
ax.set_xlabel("液体を満たした後 ÷ 満たす前")
save(fig)
