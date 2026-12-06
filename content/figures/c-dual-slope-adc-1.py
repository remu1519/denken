from figlib import plot, save

fig, ax = plot(5.4, 3.6)
T1 = 1.0
for vx, ls, lab in [(1.0, "-", "$V_x$ 大"), (0.55, "--", "$V_x$ 小")]:
    T2 = T1 * vx
    ax.plot([0, T1, T1 + T2], [0, vx, 0], color="black", lw=2, ls=ls)
    ax.text(T1 + T2 + 0.03, 0.04, lab, fontsize=11)
ax.axvline(T1, color="black", lw=0.8, ls=":")
arrow = dict(arrowstyle="<|-|>", color="black", lw=1)
ax.annotate("", xy=(0, -0.1), xytext=(T1, -0.1), arrowprops=arrow)
ax.text(T1 / 2, -0.17, "$T_1$ 一定", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(T1, -0.1), xytext=(2 * T1, -0.1), arrowprops=arrow)
ax.text(1.5 * T1, -0.17, "$T_2$ を数える", ha="center", va="top", fontsize=12)
ax.text(0.15, 0.62, "$V_x$ で\n上る", fontsize=12)
ax.text(1.55, 0.62, "$V_r$ で\n下る", fontsize=12)
ax.set_xlim(-0.05, 2.4)
ax.set_ylim(-0.45, 1.15)
ax.set_xticks([])
ax.set_yticks([0])
ax.set_xlabel("時間")
ax.set_ylabel("積分器の出力")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
save(fig)
