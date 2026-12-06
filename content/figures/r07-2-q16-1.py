from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().length(d.unit * 1.5).label("$E$ = 40 V", loc="top")
    d += elm.Line().right().length(d.unit * 0.8)
    d += (t1 := elm.Dot())
    d += elm.Resistor().down().length(d.unit * 1.5).label("20 Ω\n2 A", loc="bottom")
    d += (b1 := elm.Dot())
    d += elm.Line().left().length(d.unit * 0.8)
    d += elm.Line().at(t1.center).right().length(d.unit * 1.1)
    d += (t2 := elm.Dot())
    d += elm.Resistor().down().length(d.unit * 1.5).label("$R$\n0.5 A", loc="bottom")
    d += (b2 := elm.Dot())
    d += elm.Line().left().tox(b1.center)
    d += elm.Line().at(t2.center).right().length(d.unit * 1.1)
    d += elm.Resistor().down().length(d.unit * 1.5).label("20 Ω\n2 A", loc="bottom")
    d += elm.Line().left().tox(b2.center)
save(d)
