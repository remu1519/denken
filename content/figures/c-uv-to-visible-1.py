from figlib import plot, save

fig, ax = plot(5.0, 3.4)
ax.axis("off")
ax.plot([0.5, 2.5], [0, 0], color="black", lw=2)
ax.plot([0.5, 2.5], [4.9, 4.9], color="black", lw=2)
ax.text(1.5, -0.6, "水銀原子", ha="center", fontsize=12)
ax.annotate("", xy=(1.5, 0.05), xytext=(1.5, 4.85),
            arrowprops=dict(arrowstyle="->", color="black", lw=2))
ax.text(1.65, 2.4, "4.9 eV\n紫外線", fontsize=12)
ax.plot([4.2, 6.6], [0, 0], color="black", lw=2)
ax.plot([4.2, 6.6], [4.9, 4.9], color="black", lw=2)
ax.plot([4.2, 6.6], [2.4, 2.4], color="black", lw=2, ls="--")
ax.text(5.4, -0.6, "蛍光体", ha="center", fontsize=12)
ax.annotate("", xy=(4.6, 4.85), xytext=(4.6, 0.05),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.4))
ax.text(4.45, 3.4, "吸収", ha="right", fontsize=12)
ax.annotate("", xy=(5.4, 2.45), xytext=(5.4, 4.85),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.2, ls=":"))
ax.text(5.55, 3.5, "熱", fontsize=12)
ax.annotate("", xy=(6.2, 0.05), xytext=(6.2, 2.35),
            arrowprops=dict(arrowstyle="->", color="black", lw=2))
ax.text(6.35, 1.0, "約 2.3 eV\n可視光", fontsize=12)
ax.set_xlim(0, 8.2)
ax.set_ylim(-0.9, 5.3)
save(fig)
