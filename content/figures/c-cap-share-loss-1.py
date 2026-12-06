from figlib import plot, save

fig, ax = plot(5.0, 3.4)
# つなぐ前: C1 8 μJ + C2 16 μJ = 24 μJ、つないだ後: 64/3 ≈ 21.3 μJ
ax.bar(0, 8, width=0.5, color="0.85", edgecolor="black")
ax.bar(0, 16, width=0.5, bottom=8, color="0.6", edgecolor="black")
ax.text(0, 4, "$C_1$  8", ha="center", va="center", fontsize=12)
ax.text(0, 16, "$C_2$  16", ha="center", va="center", fontsize=12)
after = 64 / 3
ax.bar(1, after, width=0.5, color="0.75", edgecolor="black")
ax.bar(1, 24 - after, width=0.5, bottom=after, color="none", edgecolor="black", ls="--")
ax.text(1, after / 2, "21.3", ha="center", va="center", fontsize=12)
ax.annotate("熱と電波で\n消える 2.7", xy=(1.25, after + 1.3), xytext=(1.45, 17),
            fontsize=12, va="center", arrowprops=dict(arrowstyle="->", color="black"))
ax.set_xticks([0, 1])
ax.set_xticklabels(["つなぐ前", "つないだ後"])
ax.set_xlim(-0.5, 2.3)
ax.set_ylim(0, 27)
ax.set_yticks([0, 24])
ax.set_ylabel("静電エネルギー [μJ]")
save(fig)
