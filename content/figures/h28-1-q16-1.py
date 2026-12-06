from figlib import plot, save

fig, ax = plot(5.0, 2.4)
ax.axhline(0, color="black", lw=1.2)
ax.plot([31.21], [0], "ko", ms=9)
ax.plot([31.25], [0], "ko", ms=9, mfc="white", mew=1.6)
ax.text(31.205, 0.35, "真の値\n$T$ = 31.21 Ω", ha="right", fontsize=12)
ax.text(31.255, 0.35, "測定値\n$M$ = 31.25 Ω", ha="left", fontsize=12)
ax.annotate("", xy=(31.25, -0.3), xytext=(31.21, -0.3),
            arrowprops=dict(arrowstyle="<|-|>", color="black", lw=1.4))
ax.text(31.23, -0.85, "絶対誤差 $M - T$ = 0.04 Ω", ha="center", fontsize=12)
ax.set_xlim(31.15, 31.31)
ax.set_ylim(-1.1, 1.1)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)
ax.tick_params(axis="x", length=0, labelbottom=False)
save(fig)
