from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.SourceV().up().label("$V$", loc="left")
    d += elm.Line().right().length(d.unit * 0.8)
    d += elm.CurrentLabelInline(direction="in").at(d.elements[-1].center).label("$I$", loc="top")
    d += (top := elm.Dot())
    d.push()
    d += elm.Resistor().down().label("$R$", loc="bottom")
    d += elm.CurrentLabelInline(direction="in").at(d.elements[-1].start).label("$\\frac{V}{R}$", ofst=0.15)
    d += (bot := elm.Dot())
    d.pop()
    d += elm.Line().right().length(d.unit * 1.2)
    d += elm.Resistor().down().label("$R_x$", loc="bottom")
    d += elm.Line().left().length(d.unit * 1.2)
    d += elm.Line().left().length(d.unit * 0.8)
    d += elm.Label().at((top.center[0] + d.unit * 1.2 + 0.9, top.center[1] - d.unit * 0.25)).label("$I - \\frac{V}{R}$")
save(d)
