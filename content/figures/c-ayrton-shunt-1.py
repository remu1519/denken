from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("$I$ 入", loc="left")
    d += elm.Line().right().length(d.unit * 0.4)
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Resistor().right().length(d.unit * 1.6).label("コイル側 $R_L - R_s$ に $I_c$")
    d += elm.Line().down().length(d.unit * 0.6)
    q = elm.Dot()
    d += q
    d.pop()
    d += elm.Line().down().length(d.unit * 0.6)
    d += elm.Resistor().right().length(d.unit * 1.6).label("分流側 $R_s$ に $I - I_c$", loc="bottom")
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Line().right().length(d.unit * 0.4).at(q.center)
    d += elm.Dot(open=True).label("出", loc="right")
save(d)
