from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    op = elm.Opamp(leads=True).anchor("in1").at((0, 0))
    d += op
    d += elm.Line().at(op.in1).left().length(u * 0.3)
    d += elm.Dot()
    n = d.here
    d += elm.Resistor().left().label("$R$")
    d += elm.Dot(open=True).label("$v_i$", loc="left")
    d += elm.Line().at(n).up().length(u * 0.6)
    d += elm.Resistor().right().tox(op.out[0] + u * 0.3).label("$R_f$")
    d += elm.Line().down().toy(op.out[1])
    d += elm.Dot()
    d += elm.Line().left().tox(op.out[0])
    d += elm.Line().at((op.out[0] + u * 0.3, op.out[1])).right().length(u * 0.5)
    d += elm.Dot(open=True).label("$v_o$", loc="right")
    d += elm.Line().at(op.in2).left().length(u * 0.3)
    d += elm.Ground()
    d += elm.Label().at((n[0] + u * 0.3, n[1] + u * 0.2)).label("0 V", fontsize=13)
    d += elm.Label().at((n[0] - u * 0.5, n[1] - u * 0.3)).label("$I$ →", fontsize=14)
    d += elm.Label().at((n[0] + u * 0.7, n[1] + u * 0.85)).label("$I$ →", fontsize=14)
save(d)
