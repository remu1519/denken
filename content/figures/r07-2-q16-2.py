from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += (a := elm.Dot().label("a  40 V", loc="left"))
    d += elm.Line().up().length(d.unit * 0.8)
    d += elm.Resistor().right().label("16 Ω")
    d += (b := elm.Dot().label("b  $V_b$", loc="top"))
    d += elm.Resistor().right().label("4 Ω")
    d += elm.Line().down().length(d.unit * 0.8)
    d += (dd := elm.Dot().label("d  0 V", loc="right"))
    d += elm.Line().at(a.center).down().length(d.unit * 0.8)
    d += elm.Resistor().right().label("4 Ω", loc="bottom")
    d += (c := elm.Dot().label("c  $40 - V_b$", loc="bottom"))
    d += elm.Resistor().right().label("16 Ω", loc="bottom")
    d += elm.Line().up().toy(dd.center)
    d += elm.Resistor().at(b.center).to(c.center).label("80 Ω", loc="bottom")
save(d)
