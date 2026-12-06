from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.SourceI().up().label("$I$")
    d += elm.Line().right().length(d.unit * 0.9)
    d += elm.Dot()
    d.push()
    r1 = elm.Resistor().down().label("$R_1$ 小", loc="top")
    d += r1
    d += elm.CurrentLabel(top=True, length=1.0, ofst=0.6).at(r1).label("$I_1$ 多い")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * 1.4)
    r2 = elm.Resistor().down().label("$R_2$ 大", loc="top")
    d += r2
    d += elm.CurrentLabel(top=True, length=0.5, ofst=0.6).at(r2).label("$I_2$ 少ない")
    d += elm.Line().left().length(d.unit * 2.3)
save(d)
