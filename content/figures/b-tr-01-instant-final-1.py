from figlib import circuit, save
import schemdraw.elements as elm

C0, C1 = 1.25, 3.75   # コンデンサ列の左右端
L0, L1 = 5.25, 7.75   # コイル列の左右端
Y_SYM, Y_NOW, Y_END = 4.4, 3.0, 1.0

with circuit() as d:
    d += elm.Label().at((-1.0, Y_NOW)).label("スイッチ直後", fontsize=14)
    d += elm.Label().at((-1.0, Y_END)).label("十分たった後", fontsize=14)
    d += elm.Label().at(((C0 + C1) / 2, 5.1)).label("コンデンサ", fontsize=14)
    d += elm.Label().at(((L0 + L1) / 2, 5.1)).label("コイル", fontsize=14)

    d += elm.Capacitor().at((C0, Y_SYM)).right().length(2.5)
    d += elm.Inductor2(loops=3).at((L0, Y_SYM)).right().length(2.5)

    def wire(x0, y):
        d.add(elm.Line().at((x0, y)).right().length(2.5))
        d.add(elm.Label().at((x0 + 1.25, y - 0.4)).label("導線", fontsize=14))

    def gap(x0, y):
        d.add(elm.Line().at((x0, y)).right().length(0.9))
        d.add(elm.Line().at((x0 + 1.6, y)).right().length(0.9))
        d.add(elm.Label().at((x0 + 1.25, y - 0.4)).label("切れ目", fontsize=14))

    wire(C0, Y_NOW)
    gap(L0, Y_NOW)
    gap(C0, Y_END)
    wire(L0, Y_END)

    for x in (C0, C1, L0, L1):
        for y in (Y_SYM, Y_NOW, Y_END):
            d += elm.Dot().at((x, y))
save(d)
