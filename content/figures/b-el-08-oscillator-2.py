from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    op = elm.Opamp(leads=True).at((0, 0)).anchor("in1")
    d += op
    # 負帰還: − 端子へ抵抗で戻す
    d += elm.Line().at(op.in1).left().length(u * 0.3)
    d += elm.Dot()
    n = d.here
    d += elm.Line().up().length(u * 0.6)
    d += elm.Resistor().right().tox(op.out[0] + u * 0.4).label("$R_f$")
    d += elm.Line().down().toy(op.out[1])
    d += elm.Dot()
    d += elm.Line().left().tox(op.out[0])
    d += elm.Line().at((op.out[0] + u * 0.4, op.out[1])).right().length(u * 0.4)
    d += elm.Dot(open=True).label("出力", loc="right")
    d += elm.Resistor().at(n).left().length(u * 0.9).label("$R_1$", loc="bottom")
    d += elm.Ground()
    # 正帰還: + 端子へ RC で戻す
    d += elm.Line().at((op.out[0] + u * 0.4, op.out[1])).down().toy(op.in2[1] - u * 1.1)
    d += elm.Resistor().left().length(u * 0.9).label("$R$", loc="bottom")
    d += elm.Capacitor().left().length(u * 0.9).label("$C$", loc="bottom")
    d += elm.Line().left().tox(op.in2[0] - u * 0.6)
    d += elm.Dot()
    p = d.here
    d += elm.Line().up().toy(op.in2[1])
    d += elm.Line().right().tox(op.in2[0])
    d += elm.Line().at(p).left().length(u * 0.5)
    d += elm.Dot()
    q = d.here
    d += elm.Resistor().down().length(u * 0.9).label("$R$", loc="bottom")
    d += elm.Ground()
    d += elm.Line().at(q).left().length(u * 0.6)
    d += elm.Capacitor().down().length(u * 0.9).label("$C$")
    d += elm.Ground()
save(d)
