from figlib import plot, save

fig, ax = plot(5.0, 3.4)
# 横軸 Ψ、縦軸 i。高さ i、幅 dΨ の帯を足すと三角形
ax.fill([0, 3, 3], [0, 0, 3], color="0.85", lw=0)
ax.plot([0, 3.4], [0, 3.4], color="black", lw=1.2)
x0, dx = 1.8, 0.18
ax.fill([x0, x0 + dx, x0 + dx, x0], [0, 0, x0, x0], color="0.35", lw=0)
ax.annotate("高さ $i$、幅 $d\\Psi$", xy=(x0, 1.3), xytext=(0.1, 2.6), fontsize=13,
            arrowprops=dict(arrowstyle="->", color="black", lw=1))
ax.plot([3, 3], [0, 3], color="black", lw=0.8, ls=":")
ax.plot([0, 3], [3, 3], color="black", lw=0.8, ls=":")
ax.text(2.6, 0.45, "$\\frac{1}{2}LI^2$", ha="center", fontsize=14)
ax.set_xlim(0, 3.8)
ax.set_ylim(0, 3.6)
ax.set_xticks([3])
ax.set_xticklabels(["$LI$"])
ax.set_yticks([3])
ax.set_yticklabels(["$I$"])
ax.set_xlabel("磁束鎖交数 $\\Psi$")
ax.set_ylabel("電流 $i$")
save(fig)
