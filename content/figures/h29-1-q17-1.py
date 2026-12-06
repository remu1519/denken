from figlib import plot, save

fig, ax = plot()
g = 12  # 空隙は見やすく広げて描く
xs = [0, 200, 200, 200 + g, 200 + g, 300 - g, 300 - g, 300]
ys = [1 / 2000, 1 / 2000, 1, 1, 1 / 1000, 1 / 1000, 1, 1]
ax.step(xs, ys, where="post", color="black", lw=2.2)
ax.set_yscale("log")
ax.set_ylim(1e-4, 10)
ax.set_xlim(0, 310)
ax.set_xlabel("$x$ [mm]")
ax.set_ylabel("$H / H_0$")
ax.text(100, 5e-4 * 1.6, "鉄心1  1/2000", ha="center", fontsize=13)
ax.text(250, 1e-3 * 1.6, "鉄心2\n1/1000", ha="center", fontsize=13)
ax.text(250, 2.0, "空隙  1", ha="center", fontsize=13)
save(fig)
