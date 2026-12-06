from figlib import plot, save

fig, ax = plot(5.6, 3.2)
box = dict(boxstyle="round,pad=0.5", facecolor="0.9", edgecolor="black", lw=1.4)
ax.text(1.2, 2.0, "磁気抵抗\n$R_m = \\dfrac{NI}{\\Phi}$\n[A/Wb]", ha="center", va="center", fontsize=14, bbox=box)
ax.text(4.4, 2.0, "インダクタンス\n$L = \\dfrac{N\\Phi}{I}$\n[Wb/A] = [H]", ha="center", va="center", fontsize=14,
        bbox=dict(boxstyle="round,pad=0.5", facecolor="white", edgecolor="black", lw=1.4))
ax.annotate("", xy=(3.25, 2.0), xytext=(2.35, 2.0),
            arrowprops=dict(arrowstyle="<|-|>", color="black", lw=1.8))
ax.text(2.8, 2.35, "分母と分子が\n入れ替わる", ha="center", va="bottom", fontsize=12)
ax.text(2.8, 0.45, "[A/Wb] = 1/[H] = [H$^{-1}$]", ha="center", va="center", fontsize=15)
ax.set_xlim(0, 5.6)
ax.set_ylim(0, 3.4)
ax.axis("off")
save(fig)
