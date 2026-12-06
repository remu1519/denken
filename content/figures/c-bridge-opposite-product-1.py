from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.SourceSin().up().length(d.unit * 2).label("$\\dot{E}$")
    d += elm.Line().right()
    d += (a := elm.Dot())
    d += elm.RBox().down().label("$\\dot{Z}_1$")
    d += (p := elm.Dot().label("P", loc="left"))
    d += elm.RBox().down().label("$\\dot{Z}_2$")
    d += (b := elm.Dot())
    d += elm.Line().left()
    d += elm.Line().at(a.center).right().length(d.unit * 1.6)
    d += elm.RBox().down().label("$\\dot{Z}_3$", loc="bottom")
    d += (q := elm.Dot().label("Q", loc="right"))
    d += elm.RBox().down().label("$\\dot{Z}_4$", loc="bottom")
    d += elm.Line().left().tox(b.center)
    d += elm.Line().at(p.center).to(q.center).linestyle("--")
    d += elm.Label().at(((p.center[0] + q.center[0]) / 2, p.center[1] + 0.35)).label("D")
save(d)
