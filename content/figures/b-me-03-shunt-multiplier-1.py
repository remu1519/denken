from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("$I$ 入る", loc="left")
    d += elm.Line().right().length(d.unit * 0.5)
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.MeterA().right().length(d.unit * 1.6).label("電流計 $r_a$ に $I_a$", ofst=0.3)
    d += elm.Line().down().length(d.unit * 0.6)
    q = elm.Dot()
    d += q
    d.pop()
    d += elm.Line().down().length(d.unit * 0.6)
    d += elm.Resistor().right().length(d.unit * 1.6).label("分流器 $R_s$ に $I - I_a$", loc="bottom")
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Line().right().length(d.unit * 0.5).at(q.center)
    d += elm.Dot(open=True).label("出る", loc="right")
save(d)
