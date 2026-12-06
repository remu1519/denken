from figlib import plot, save

fig, ax = plot()
vb = 80 / 9
pts = [("a", 0, 40), ("b", 1, vb), ("c", 2, 40 - vb), ("d", 3, 0)]
ax.axhline(20, color="black", ls="--", lw=1)
ax.text(3.3, 20.8, "20 V")
for name, x, v in pts:
    ax.plot([x], [v], "o", color="black", ms=8)
    ax.text(x + 0.12, v + 1.2, f"{name}  {v:.1f} V", fontsize=13)
ax.annotate("", xy=(2, 40 - vb), xytext=(1, vb),
            arrowprops=dict(arrowstyle="<->", color="black", lw=1, ls=":", shrinkA=10, shrinkB=10))
ax.set_xticks([])
ax.set_xlim(-0.4, 3.9)
ax.set_ylim(-3, 45)
ax.set_ylabel("電位 [V]")
ax.spines["bottom"].set_visible(False)
save(fig)
