from figlib import plot, save

fig, ax = plot(5.0, 3.4)
# 正に帯電した広い平面 (中央の横線)
ax.plot([0, 4], [0, 0], color="black", lw=4)
ax.text(4.1, 0, "$+\\sigma$", va="center", fontsize=15)
xs = [0.4, 1.2, 2.0, 2.8, 3.6]
for x in xs:
    ax.annotate("", xy=(x, 2.0), xytext=(x, 0.05),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.3))
    ax.annotate("", xy=(x, -2.0), xytext=(x, -0.05),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.3))
# 近くと遠くの同じ幅の窓
for y in [0.5, 1.6]:
    ax.add_patch(__import__("matplotlib").patches.Rectangle(
        (0.8, y - 0.12), 1.6, 0.24, fill=True, color="0.8", zorder=0))
ax.text(4.1, 1.6, "遠く: 2 本", va="center", fontsize=12)
ax.text(4.1, 0.5, "近く: 2 本", va="center", fontsize=12)
ax.text(4.1, 1.05, "同じ密度", va="center", fontsize=12)
ax.set_xlim(-0.2, 5.4)
ax.set_ylim(-2.2, 2.2)
ax.axis("off")
save(fig)
