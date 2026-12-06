from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += elm.Dot(open=True).label("a", loc="left")
    d += elm.Resistor().right().label("$R$", loc="top")
    d += (j1 := elm.Dot())
    d.push()
    d += elm.Line().up().length(u * 0.5)
    d += elm.Resistor().right().label("$R$", loc="top")
    d += elm.Line().down().length(u * 0.5)
    d += (j2 := elm.Dot())
    d.pop()
    d += elm.Line().down().length(u * 0.5)
    d += elm.Resistor().right().label("$R_x$", loc="bottom")
    d += elm.Line().up().length(u * 0.5)
    d += elm.Line().right().at(j2.center).length(u * 0.5)
    d += elm.Dot(open=True).label("b", loc="right")
    x1, y1 = j1.center
    x2, y2 = j2.center
    yl = y1 - u * 0.5 - 1.5
    d += elm.Label().at((u / 2, yl)).label("直列分 $R$", fontsize=15)
    d += elm.Label().at(((x1 + x2) / 2, yl)).label("並列分 $0.8R$", fontsize=15)
    d += elm.Label().at(((x2 + 0.5 * u) / 2, y1 + u * 0.5 + 1.4)).label("a-b 間の合計 $1.8R$", fontsize=15)
save(d)
