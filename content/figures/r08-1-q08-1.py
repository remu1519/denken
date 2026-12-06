from figlib import plot, save

# 左の枝の電圧三角形: 抵抗 16 V と コンデンサ 12 V は直角、合成が E = 20 V
fig, ax = plot()
ax.set_aspect("equal")
kw = dict(head_width=0.7, head_length=1.0, length_includes_head=True, color="black")
ax.arrow(0, 0, 16, 0, lw=2.2, **kw)
ax.arrow(16, 0, 0, -12, lw=1.4, **kw)
ax.arrow(0, 0, 16, -12, lw=1.4, ls="--", **kw)
ax.text(8, 0.9, "$V_R = 2 \\times 8 = 16$ V", ha="center", fontsize=14)
ax.text(16.8, -6, "$V_C = 12$ V", ha="left", va="center", fontsize=14)
ax.text(6.2, -7.8, "$E = 20$ V", ha="right", va="center", fontsize=14)
ax.text(16, 3.4, "電流 $I_1 = 2$ A と同じ向き", ha="right", fontsize=12)
ax.set_xlim(-1, 26)
ax.set_ylim(-14, 5)
ax.axis("off")
save(fig)
