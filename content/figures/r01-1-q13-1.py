from figlib import plot, save
from matplotlib.patches import Rectangle, Circle

fig, ax = plot(5.8, 3.0)
ax.set_xlim(0, 11.5)
ax.set_ylim(0, 5.6)
ax.axis("off")
kw = dict(arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
# 加え合わせ点
ax.add_patch(Circle((2.6, 4.2), 0.3, fill=False, lw=1.5))
ax.annotate("", xy=(2.3, 4.2), xytext=(0.3, 4.2), **kw)
ax.text(0.3, 4.55, "$v_i$", fontsize=15)
ax.text(1.9, 4.5, "+", fontsize=14)
ax.text(2.85, 3.45, "−", fontsize=16)
# 増幅回路
ax.add_patch(Rectangle((5.2, 3.5), 2.4, 1.4, fill=False, lw=1.5))
ax.text(6.4, 4.2, "$A_v$", fontsize=17, ha="center", va="center")
ax.annotate("", xy=(5.2, 4.2), xytext=(2.9, 4.2), **kw)
ax.text(3.0, 4.55, "$v_i-\\beta v_o$", fontsize=13)
ax.annotate("", xy=(11.2, 4.2), xytext=(7.6, 4.2), **kw)
ax.text(10.2, 4.55, "$v_o$", fontsize=15)
# 帰還回路
ax.plot([9.2, 9.2, 7.6], [4.2, 1.0, 1.0], color="black", lw=1.5)
ax.plot(9.2, 4.2, "ko", ms=5)
ax.add_patch(Rectangle((5.2, 0.3), 2.4, 1.4, fill=False, lw=1.5))
ax.text(6.4, 1.0, "$\\beta$", fontsize=17, ha="center", va="center")
ax.plot([5.2, 2.6], [1.0, 1.0], color="black", lw=1.5)
ax.annotate("", xy=(2.6, 3.9), xytext=(2.6, 1.0), **kw)
ax.text(2.8, 1.35, "$\\beta v_o$", fontsize=14)
save(fig)
