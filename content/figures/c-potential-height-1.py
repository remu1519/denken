from figlib import plot, save

fig, ax = plot()
fig.set_size_inches(7, 4)
names = ["電源−", "電源+", "A", "B", "右端", "C", "D", "電源−"]
v = [0, 100, 80, 60, 40, 20, 8, 0]
x = list(range(len(v)))
ax.plot(x, v, color="black", marker="o")
for xi, vi in zip(x, v):
    ax.annotate(f"{vi}", (xi, vi), textcoords="offset points", xytext=(0, 8), ha="center")
ax.set_xticks(x)
ax.set_xticklabels(names)
ax.set_ylabel("電位 [V]")
ax.set_ylim(-5, 115)
ax.hlines(8, 2, 6, colors="black", linestyles=":")
ax.annotate("", xy=(2, 8), xytext=(2, 80),
            arrowprops=dict(arrowstyle="<->", color="black", linestyle="--"))
ax.text(2.15, 40, "A−D\n72 V", ha="left")
save(fig)
