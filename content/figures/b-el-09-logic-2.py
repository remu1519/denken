from figlib import circuit, save
import schemdraw.elements as elm
import schemdraw.logic as logic

with circuit() as d:
    n = d.add(logic.Not().right().at((0, 1.0)))
    d.add(elm.Line().left().at(n.in1).length(1.0))
    d.add(elm.Label().label("A", loc="left"))
    g = d.add(logic.And(inputs=2).right().anchor("in1").at((n.out[0] + 3.0, 0)))
    xm = n.out[0] + 1.5
    d.add(elm.Line().at(n.out).to((xm, n.out[1])).label("C", loc="top"))
    d.add(elm.Line().at((xm, n.out[1])).to((xm, g.in1[1])))
    d.add(elm.Line().at((xm, g.in1[1])).to(g.in1))
    d.add(elm.Line().left().at(g.in2).to((n.in1[0] - 1.0, g.in2[1])))
    d.add(elm.Label().label("B", loc="left"))
    d.add(elm.Line().right().at(g.out).length(1.2))
    d.add(elm.Label().label("Y", loc="right"))
save(d)
