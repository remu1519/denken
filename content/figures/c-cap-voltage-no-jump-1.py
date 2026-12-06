from figlib import save
import matplotlib.pyplot as plt
import numpy as np

fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.2, 4.4), sharex=True)
tb = np.linspace(-1, 0, 50)
ta = np.linspace(0, 3, 300)
a1.plot(tb, np.ones_like(tb), color="black", lw=2)
a1.plot(ta, np.exp(-ta), color="black", lw=2)
a1.set_ylim(0, 1.2)
a1.set_yticks([0, 1])
a1.set_yticklabels(["0", "$E$"])
a1.set_ylabel("$v_C$")
a1.text(0.15, 1.02, "途切れずつながる", fontsize=12)
a2.plot(tb, np.zeros_like(tb), color="black", lw=2)
a2.plot([0, 0], [0, 1], color="black", lw=1.2, ls="--")
a2.plot(ta, np.exp(-ta), color="black", lw=2)
a2.set_ylim(0, 1.2)
a2.set_yticks([0, 1])
a2.set_yticklabels(["0", "$E/R$"])
a2.set_ylabel("放電電流 $i$")
a2.text(0.15, 1.02, "一瞬で跳ぶ", fontsize=12)
for a in (a1, a2):
    a.axvline(0, color="black", lw=0.6, ls=":")
a2.set_xlim(-1, 3)
a2.set_xticks([0])
a2.set_xticklabels(["切換え $t=0$"])
save(fig)
