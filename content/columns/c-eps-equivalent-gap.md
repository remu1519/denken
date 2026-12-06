---
id: c-eps-equivalent-gap
title: 誘電体の層は厚さを比誘電率で割った真空の隙間とみなせるわけ
field: 静電気
related: [r06-2-q01, r07-2-q17]
---
間隔 6 [mm] の極板に、$\varepsilon_r = 2$ で 2 [mm] と $\varepsilon_r = 4$ で 4 [mm] の誘電体を重ねる。このコンデンサは、真空なら何 [mm] の隙間と同じ容量になるのか。
---
層の境目には外とつながった導体がないので、どの層にも同じ電荷 $Q$ が向かい合う。面積 $S$ も同じだから、電束密度
$$D = \frac{Q}{S}$$
はどの層でも等しい。
---
電界は $E = \frac{D}{\varepsilon_0 \varepsilon_r}$ なので、比誘電率が大きい層ほど電界は弱い。層の電圧は電界 × 厚さで
$$V_i = \frac{D}{\varepsilon_0} \cdot \frac{d_i}{\varepsilon_r}$$
になる。
---
つまり各層は、厚さ $\frac{d_i}{\varepsilon_r}$ の真空の隙間と同じ電圧しか生まない。全体の電圧は足し算なので、層を全部この換算厚さに直して足せば、1枚の真空コンデンサになる。

![誘電体の層を真空の厚さに換算する](figures/c-eps-equivalent-gap-1.svg)
---
R6 下期 問1 では $\frac{2}{2} + \frac{4}{4} = 2$ [mm] の真空と同じなので、
$$Q = \frac{\varepsilon_0 S V}{2 \times 10^{-3}} \approx 5.3 \times 10^{-9} \text{ [C]}$$
と直列合成を経ずに一発で出る。
