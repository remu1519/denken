from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("+", loc="left")
    d += elm.Line().right().length(d.unit * 0.4)
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Resistor().right().label("$r$ = 5 Ω")
    d += elm.Resistor().right().label("$R_0$ = 19 Ω")
    d += elm.Resistor().right().label("$R_2$")
    d += elm.Line().down().length(d.unit * 0.6)
    q = elm.Dot()
    d += q
    d.pop()
    d += elm.Line().down().length(d.unit * 0.6)
    d += elm.Line().right().length(d.unit * 1.0)
    d += elm.Resistor().right().label("$R_1$", loc="bottom")
    d += elm.Line().right().length(d.unit * 1.0)
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Line().right().length(d.unit * 0.4).at(q.center)
    d += elm.Dot(open=True).label("A", loc="right")
    d += elm.Label().at((d.unit * 1.9, d.unit * 1.1)).label("コイル側 4 mA")
    d += elm.Label().at((d.unit * 1.9, -d.unit * 1.15)).label("分流 996 mA")
save(d)
