from figlib import plot, save

fig, ax = plot(5.0, 3.0)
labels = ["負荷なし", "負荷あり"]
heat = [100, 80]
elec = [0, 20]
y = [1, 0]
ax.barh(y, heat, color="0.8", edgecolor="black", height=0.5)
ax.barh(y, elec, left=heat, color="white", edgecolor="black", hatch="//", height=0.5)
ax.text(50, 1, "全部 熱", ha="center", va="center", fontsize=12)
ax.text(40, 0, "熱", ha="center", va="center", fontsize=12)
ax.text(90, -0.45, "電気として\n外へ", ha="center", va="top", fontsize=11)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=12)
ax.set_xticks([])
ax.set_xlabel("吸収した光のエネルギー →")
ax.set_xlim(0, 105)
ax.set_ylim(-1.1, 1.5)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
save(fig)
