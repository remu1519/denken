from figlib import plot, save

fig, ax = plot(4.6, 3.0)
ax.fill_between([0, 1], [0, 1], color="0.85")
ax.plot([0, 1], [0, 1], color="black", lw=2)
ax.plot([1, 1], [0, 1], color="black", ls=":")
ax.set_xlim(0, 1.15)
ax.set_ylim(0, 1.15)
ax.set_xticks([0, 1], ["0", "$Q$"])
ax.set_yticks([0, 1], ["0", "$V$"])
ax.set_xlabel("運んだ電荷 $q$")
ax.set_ylabel("電圧 $v = q / C$")
ax.text(0.62, 0.25, "面積 $= \\frac{1}{2}QV$", fontsize=14)
save(fig)
