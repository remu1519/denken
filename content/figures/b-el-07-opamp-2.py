from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    op = elm.Opamp(leads=True, flip=True).anchor("in2").at((0, 0))
    d += op
    d += elm.Line().at(op.in2).left().length(u * 1.2)
    d += elm.Dot(open=True).label("$v_i$", loc="left")
    d += elm.Line().at(op.in1).left().length(u * 0.3)
    d += elm.Dot()
    n = d.here
    d += elm.Line().down().length(u * 0.7)
    d += elm.Resistor().right().tox(op.out[0] + u * 0.3).label("$R_f$", loc="bottom")
    d += elm.Line().up().toy(op.out[1])
    d += elm.Dot()
    d += elm.Line().left().tox(op.out[0])
    d += elm.Line().at((op.out[0] + u * 0.3, op.out[1])).right().length(u * 0.5)
    d += elm.Dot(open=True).label("$v_o$", loc="right")
    d += elm.Resistor().at(n).left().length(u * 0.9).label("$R$")
    d += elm.Ground()
    d += elm.Label().at((n[0] + u * 0.3, n[1] - u * 0.25)).label("$v_i$", fontsize=14)
save(d)
