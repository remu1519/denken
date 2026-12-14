from figlib import circuit, save
import schemdraw.elements as elm

AW = dict(headwidth=0.25, headlength=0.3)

with circuit() as d:
    bat = elm.BatteryCell().up().length(d.unit * 2).label("12 [V]", loc="top", ofst=0.3)
    d += bat
    d += elm.Arrow(**AW).right().length(d.unit * 0.8).label("6 [A]", ofst=0.2)
    d += (a := elm.Dot())
    d += elm.Arrow(**AW).down().length(d.unit * 0.5).label("4 [A]", loc="bottom", ofst=0.15)
    d += elm.Resistor().down().length(d.unit * 0.75).label("1 [Ω]", loc="bottom")
    d += elm.Resistor().down().length(d.unit * 0.75).label("2 [Ω]", loc="bottom")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(bat.start)
    d += elm.Line().at(a.center).right().length(d.unit * 1.8)
    d += elm.Arrow(**AW).down().length(d.unit * 0.5).label("2 [A]", loc="top", ofst=0.15)
    d += elm.Resistor().down().length(d.unit * 0.75).label("2 [Ω]", loc="top")
    d += elm.Resistor().down().length(d.unit * 0.75).label("4 [Ω]", loc="top")
    d += elm.Line().left().tox(b.center)
save(d)
