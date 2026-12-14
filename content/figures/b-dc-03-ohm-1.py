from figlib import plot, save

fig, ax = plot(5.0, 3.6)
V = [0, 10]
ax.plot(V, [0, 2.0], color="black", lw=2.2)
ax.plot(V, [0, 1.0], color="black", lw=2.2, ls="--")
ax.text(5.3, 1.35, "R = 5 [Ω]", ha="right", va="bottom", fontsize=13)
ax.text(8.0, 0.55, "R = 10 [Ω]", ha="left", va="top", fontsize=13)
ax.set_xlim(0, 10.5)
ax.set_ylim(0, 2.3)
ax.set_xticks([0, 5, 10])
ax.set_yticks([0, 0.5, 1.0, 1.5, 2.0])
ax.set_xlabel("電圧 V [V]", fontsize=13)
ax.set_ylabel("電流 I [A]", fontsize=13)
save(fig)
