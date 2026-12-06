from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("+", loc="left")
    d += elm.Line().right().length(d.unit * 0.4)
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit * 0.5)
    d += elm.Resistor().right().label("$r$ = 5 Ω  4 mA")
    d += elm.Line().down().length(d.unit * 0.5)
    q = elm.Dot()
    d += q
    d.pop()
    d += elm.Line().down().length(d.unit * 0.5)
    d += elm.Resistor().right().label("$R_1+R_2+R_0$ = 20 Ω  1 mA", loc="bottom")
    d += elm.Line().up().length(d.unit * 0.5)
    d += elm.Resistor().right().at(q.center).label("$R_3$").label("5 mA", loc="bottom")
    d += elm.Dot(open=True).label("C", loc="right")
save(d)
