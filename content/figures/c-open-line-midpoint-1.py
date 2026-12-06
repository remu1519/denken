from figlib import plot, save

# a から c への電位の下り方。左右対称なので B' はちょうど真ん中
fig, ax = plot(4.8, 3.2)
x = [0, 1, 2, 3, 4]
v = [0.5, 0.5 - 3/8, 0, -0.5 + 3/8, -0.5]
ax.plot(x, v, color="black", lw=2.2, marker="o", ms=7)
ax.axhline(0, color="0.6", lw=0.8, ls="--")
for xi, s in zip(x, ["a", "A", "B'", "C'", "c"]):
    ax.text(xi, -0.66, s, ha="center", fontsize=14)
ax.text(0.62, 0.4, "$\\frac{3}{8}V$", fontsize=14)
ax.text(1.5, 0.15, "$\\frac{1}{8}V$", fontsize=14)
ax.text(2.6, -0.01, "$\\frac{1}{8}V$", fontsize=14)
ax.text(3.62, -0.22, "$\\frac{3}{8}V$", fontsize=14)
ax.set_xticks([])
ax.set_yticks([0.5, 0, -0.5])
ax.set_yticklabels(["$+V/2$", "0", "$-V/2$"])
ax.set_ylabel("電位")
ax.set_xlim(-0.3, 4.3)
ax.set_ylim(-0.72, 0.62)
ax.spines["bottom"].set_visible(False)
save(fig)
