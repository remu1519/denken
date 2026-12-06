from figlib import plot, save

fig, ax = plot(5.0, 2.6)
ax.axhline(0, color="black", lw=1.2)
pts = [(4, 1/4, "$+4$ V\n重み 1/4"), (-2, 1/2, "$-2$ V\n重み 1/2"), (0, 1/5, "0 V\n重み 1/5")]
for x, w, s in pts:
    ax.plot([x], [0], "o", color="black", markersize=60 * w, markerfacecolor="0.75")
    ax.text(x, 0.45, s, ha="center", va="bottom", fontsize=12)
ax.plot([0, -0.35, 0.35, 0], [-0.15, -0.75, -0.75, -0.15], color="black", lw=2)
ax.text(0, -1.05, "つり合う点 $V$ = 0", ha="center", va="top", fontsize=12)
ax.set_xlim(-3.2, 5.2)
ax.set_ylim(-1.6, 1.4)
ax.axis("off")
save(fig)
