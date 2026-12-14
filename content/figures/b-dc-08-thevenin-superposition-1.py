from figlib import circuit, save
import schemdraw.elements as elm

AW = dict(headwidth=0.25, headlength=0.3)

with circuit() as d:
    # 左: 前の回の回路から真ん中の 2 Ω を外し、a-b を開放
    d += elm.BatteryCell().up(2.0).reverse().label("10 [V]", loc="top", ofst=0.3)
    d += elm.Resistor().up(2.5).label("2 [Ω]", loc="top")
    d += elm.Line().right(2.0)
    a = elm.Dot(open=True).label("a", loc="top")
    d += a
    d += elm.Line().right(2.0)
    d += elm.Resistor().down(2.5).label("2 [Ω]", loc="bottom")
    d += elm.BatteryCell().down(2.0).label("2 [V]", loc="bottom", ofst=0.3)
    d += elm.Line().left(2.0)
    bt = elm.Dot(open=True).label("b", loc="bottom")
    d += bt
    d += elm.Line().left(2.0)
    ym = (a.center[1] + bt.center[1]) / 2
    d += elm.Label().at((a.center[0], ym)).label("a-b の電圧\n6 [V]", fontsize=14)

    # 矢印
    d += elm.Arrow(lw=2.5, headwidth=0.4, headlength=0.5).at((a.center[0] + 4.9, ym)).right(1.6)

    # 右: テブナンの等価回路 6 V と 1 Ω に 2 Ω をつなぐ
    x0 = a.center[0] + 9.2
    y0 = bt.center[1]
    d += elm.BatteryCell().at((x0, y0)).up(2.0).reverse().label("6 [V]", loc="top", ofst=0.3)
    d += elm.Resistor().up(2.5).label("1 [Ω]", loc="top")
    d += elm.Line().right(1.2)
    d += elm.Dot(open=True).label("a", loc="top")
    d += elm.Line().right(0.6)
    d += elm.Arrow(**AW).right(1.4).label("2 [A]", ofst=0.2)
    d += elm.Resistor().down(4.5).label("2 [Ω]", loc="bottom")
    d += elm.Line().left(2.0)
    d += elm.Dot(open=True).label("b", loc="bottom")
    d += elm.Line().left(1.2)
save(d)
