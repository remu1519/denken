from figlib import plot, save

fig, ax = plot(5.4, 3.6)
Vx, Vr, T1 = 1.0, 0.5, 1.0
T2 = T1 * Vx / Vr
ax.fill_between([0, T1], 0, Vx, color="0.75", edgecolor="black", lw=2)
ax.fill_between([T1, T1 + T2], -Vr, 0, color="0.92", edgecolor="black", lw=2, hatch="//")
ax.axhline(0, color="black", lw=0.8)
ax.text(T1 / 2, Vx / 2, "$V_x T_1$", ha="center", va="center", fontsize=14)
ax.text(T1 + T2 / 2, -Vr / 2, "$V_r T_2$", ha="center", va="center", fontsize=14,
        bbox=dict(facecolor="white", edgecolor="none"))
ax.text(T1 / 2, Vx + 0.06, "上る量", ha="center", fontsize=12)
ax.text(T1 + T2 / 2, -Vr - 0.18, "下る量", ha="center", fontsize=12)
ax.text(1.4, 0.55, "面積が等しいとき\n$V_o$ が 0 に戻る", fontsize=12)
ax.set_xticks([0, T1, T1 + T2])
ax.set_xticklabels(["0", "$T_1$", "$T_1+T_2$"], fontsize=12)
ax.set_yticks([Vx, 0, -Vr])
ax.set_yticklabels(["$V_x$", "0", "$-V_r$"], fontsize=12)
ax.set_xlim(-0.05, 3.3)
ax.set_ylim(-0.8, 1.25)
ax.set_ylabel("積分器への入力 $V_i$")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
save(fig)
