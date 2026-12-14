from figlib import circuit, save
import schemdraw.elements as elm

AW = dict(headwidth=0.25, headlength=0.3)

with circuit() as d:
    # 左の枝: 10 V の電池と 2 Ω
    b1 = elm.BatteryCell().up(2.0).reverse().label("10 [V]", loc="bottom", ofst=0.3)
    d += b1
    d += elm.Resistor().up(2.5).label("2 [Ω]", loc="bottom")
    d += elm.Arrow(**AW).right(1.5).label("$I_1$", ofst=0.2)
    d += elm.Line().right(1.5)
    # 真ん中の枝: 2 Ω
    d.push()
    d += elm.Arrow(**AW).down(1.0).label("$I_3$", loc="bottom", ofst=0.2)
    d += elm.Resistor().down(2.5).label("2 [Ω]", loc="bottom")
    d += elm.Line().down(1.0)
    d.pop()
    # 右の枝: 2 Ω と 2 V の電池、仮の向きは分岐点へ入る向き
    d += elm.Line().right(1.5)
    d += elm.Arrow(**AW).left(1.5).at((d.here[0] + 1.5, d.here[1])).label("$I_2$", ofst=0.2)
    d += elm.Line().right(1.5)
    d += elm.Resistor().down(2.5).label("2 [Ω]", loc="top")
    d += elm.BatteryCell().down(2.0).label("2 [V]", loc="top", ofst=0.3)
    d += elm.Line().left().tox(b1.start)
save(d)
