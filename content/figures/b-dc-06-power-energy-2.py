from figlib import circuit, save
import schemdraw.elements as elm

AW = dict(headwidth=0.25, headlength=0.3)

with circuit() as d:
    bat = elm.BatteryCell().up().length(4.0).label("6 [V]", loc="bottom", ofst=0.3)
    d += bat
    d += elm.Arrow(**AW).right(1.8).label("9 [A]", ofst=0.25)
    d += elm.Line().right(1.2)
    d.push()
    d += elm.Arrow(**AW).down(1.0).label("6 [A]", loc="bottom", ofst=0.25)
    d += elm.Resistor().down(2.0).label("1 [Ω]", loc="bottom").label("36 [W]", loc="top")
    d += elm.Line().down(1.0)
    d.pop()
    d += elm.Line().right(3.5)
    d += elm.Arrow(**AW).down(1.0).label("3 [A]", loc="bottom", ofst=0.25)
    d += elm.Resistor().down(2.0).label("2 [Ω]", loc="bottom").label("18 [W]", loc="top")
    d += elm.Line().down(1.0)
    d += elm.Line().left().tox(bat.start)
save(d)
