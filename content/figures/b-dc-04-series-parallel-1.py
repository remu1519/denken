from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    bat = elm.BatteryCell().up().label("12 [V]", loc="bottom", ofst=0.3)
    d += bat
    d += elm.Arrow(headwidth=0.25, headlength=0.3).right(1.2).label("2 [A]", ofst=0.25)
    d += elm.Line().right(0.6)
    d += elm.Resistor().right().label("2 [Ω]").label("4 [V]", loc="bottom")
    d += elm.Arrow(headwidth=0.25, headlength=0.3).right(1.2).label("2 [A]", ofst=0.25)
    d += elm.Line().right(0.6)
    d += elm.Resistor().right().label("4 [Ω]").label("8 [V]", loc="bottom")
    d += elm.Line().right(1.0)
    d += elm.Line().down().toy(bat.start)
    d += elm.Line().left().tox(bat.start)
save(d)
