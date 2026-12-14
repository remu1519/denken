from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    bat = elm.BatteryCell().up().length(d.unit * 2).label("12 [V]", loc="top", ofst=0.3)
    d += bat
    d += elm.Line().right().length(d.unit * 1.0)
    d += (a := elm.Dot())
    d += elm.Resistor().down().label("1 [Ω]", loc="bottom")
    d += (p := elm.Dot().label("P  8 [V]", loc="left", ofst=0.15))
    d += elm.Resistor().down().label("2 [Ω]", loc="bottom")
    d += (b := elm.Dot().label("0 [V]", loc="bottom", ofst=0.15))
    d += elm.Line().left().tox(bat.start)
    d += elm.Line().at(a.center).right().length(d.unit * 2.2)
    d += elm.Resistor().down().label("2 [Ω]", loc="top")
    d += (q := elm.Dot().label("Q  8 [V]", loc="right", ofst=0.15))
    d += elm.Resistor().down().label("4 [Ω]", loc="top")
    d += elm.Line().left().tox(b.center)
    d += elm.Resistor().at(p.center).right().tox(q.center).label("5 [Ω]", ofst=0.2).label("電流 0", loc="bottom", ofst=0.2)
save(d)
