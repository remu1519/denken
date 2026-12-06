from figlib import plot, save
import matplotlib.patches as mp

fig, ax = plot(5.6, 4.2)
rows = [
    ("最初", [("A", "4"), ("C", "0"), ("B", "6")]),
    ("C を A に接触", [("A", "2"), ("C", "2"), ("B", "6")]),
    ("C を B に接触", [("A", "2"), ("C", "4"), ("B", "4")]),
]
xs = [1.0, 2.6, 4.2]
for i, (title, balls) in enumerate(rows):
    y = 3.0 - i * 1.25
    ax.text(-0.1, y + 0.45, title, fontsize=12, ha="left")
    for x, (name, q) in zip(xs, balls):
        ax.add_patch(mp.Circle((x, y), 0.32, fill=False, lw=1.6, color="black"))
        ax.text(x, y, q, ha="center", va="center", fontsize=14)
        ax.text(x + 0.42, y - 0.25, name, fontsize=11)
ax.text(2.6, -0.65, r"単位 $\times 10^{-8}$ C", ha="center", fontsize=11)
ax.set_xlim(-0.2, 5.0)
ax.set_ylim(-0.9, 3.8)
ax.set_aspect("equal")
ax.axis("off")
save(fig)
