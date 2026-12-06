from figlib import plot, save

fig, ax = plot(5.6, 2.6)
ax.axis("off")
ax.plot([-0.6, 4.6], [0, 0], color="black", lw=0.8, ls="--")
for x, name in [(0, "B  N極\n$+1\\times10^{-4}$ Wb"), (4, "C  S極\n$-1\\times10^{-4}$ Wb")]:
    ax.plot(x, 0, "o", color="black", ms=14)
    ax.text(x, -0.35, name, ha="center", va="top", fontsize=12)
ax.plot(3, 0, "o", color="black", ms=8)
ax.text(3, -0.35, "A", ha="center", va="top", fontsize=13)
# H_C (long) and H_B (short), both to the right
ax.annotate("", xy=(4.3, 0.95), xytext=(3, 0.95),
            arrowprops=dict(arrowstyle="-|>", lw=2.4, color="black", mutation_scale=18))
ax.text(2.9, 0.95, "$H_C$ = 6.33  Sに引かれる", ha="right", va="center", fontsize=12)
ax.annotate("", xy=(3.45, 0.45), xytext=(3, 0.45),
            arrowprops=dict(arrowstyle="-|>", lw=1.6, color="black", mutation_scale=14))
ax.text(2.9, 0.45, "$H_B$ = 0.70  Nから押される", ha="right", va="center", fontsize=12)
ax.text(1.5, 0.12, "3 m", ha="center", fontsize=12)
ax.text(3.5, 0.12, "1 m", ha="center", fontsize=12)
ax.set_xlim(-1.0, 4.9)
ax.set_ylim(-1.1, 1.3)
save(fig)
