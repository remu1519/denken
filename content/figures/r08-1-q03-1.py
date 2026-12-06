from figlib import plot, save

fig, ax = plot(5.0, 3.6)
# Ψ = L I の直線。W は直線の下の三角形の面積
ax.plot([0, 34], [0, 3.4], color="black", lw=1.2)
ax.fill([0, 30, 30], [0, 0, 3], color="0.85", lw=0)
ax.fill([0, 10, 10], [0, 0, 1], color="0.5", lw=0)
for x, y in [(10, 1), (30, 3)]:
    ax.plot([x, x], [0, y], color="black", lw=0.8, ls=":")
    ax.plot([0, x], [y, y], color="black", lw=0.8, ls=":")
ax.text(8.6, 0.25, "$W_1$", ha="right", fontsize=13, color="white")
ax.text(22, 0.75, "$W_2 = 9W_1$", ha="center", fontsize=13)
ax.set_xlim(0, 36)
ax.set_ylim(0, 3.8)
ax.set_xticks([10, 30])
ax.set_xticklabels(["10", "30"])
ax.set_yticks([1, 3])
ax.set_yticklabels(["$\\Psi_1$", "$\\Psi_2 = 3\\Psi_1$"])
ax.set_xlabel("電流 $I$ [A]")
ax.set_ylabel("磁束鎖交数 $\\Psi$ [Wb]")
save(fig)
