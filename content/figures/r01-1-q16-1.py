from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.SourceSin().up().label("相電圧\n115.5 V", loc="top", ofst=0.3)
    d += elm.Line().right().length(d.unit * 0.5)
    d += elm.Line().right().length(d.unit * 0.5).label("$I$", loc="top")
    d += elm.Arrow().right().length(0.01)
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().label("$R$=10 Ω", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * 1.1)
    d += elm.Dot()
    d.push()
    d += elm.Inductor2().down().label("$\\omega L$=10 Ω", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * 1.1)
    d += elm.Capacitor().down().label("$1/\\omega C$=20 Ω", loc="bottom")
    d += elm.Line().left().length(d.unit * 3.2)
save(d)
