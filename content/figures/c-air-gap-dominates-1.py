from figlib import plot, save

fig, ax = plot()
names = ["鉄心1\n200 mm", "鉄心2\n98 mm", "空隙\n1 mm × 2"]
vals = [0.1, 0.098, 2.0]  # 空気に換算した長さ [mm]
bars = ax.bar(names, vals, color=["0.8", "0.8", "0.25"], edgecolor="black", width=0.6)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.05, f"{v:g} mm", ha="center", fontsize=13)
ax.set_ylabel("空気に換算した長さ [mm]")
ax.set_ylim(0, 2.4)
save(fig)
