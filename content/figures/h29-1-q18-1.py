from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += elm.Dot(open=True).at((0, 0)).label("$v_o$", loc="left")
    d += elm.Capacitor().right().label("0.1 μF")
    d += elm.Resistor().right().label("5 kΩ")
    d += elm.Dot()
    n = d.here
    d += elm.Resistor().down().label("5 kΩ", loc="top")
    b = d.here
    d.here = n
    d += elm.Line().right().length(u * 1.2)
    d += elm.Dot()
    m = d.here
    d += elm.Line().right().length(u * 0.8)
    d += elm.Dot(open=True).label("+ 入力へ", loc="right")
    d += elm.Capacitor().at(m).down().label("0.1 μF", loc="bottom")
    d += elm.Line().left().to(b)
    d += elm.Ground().at(((n[0] + m[0]) / 2, b[1]))
    d += elm.Label().at((u, -0.75)).label("直列 RC", fontsize=13)
    d += elm.Label().at(((n[0] + m[0]) / 2, n[1] - u * 0.5)).label("並列 RC", fontsize=13)
save(d)
