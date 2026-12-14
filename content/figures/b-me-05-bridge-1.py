from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    bat = elm.BatteryCell().up().length(d.unit * 2).label("$E$", loc="bottom", ofst=0.3)
    d += bat
    d += elm.Line().right().length(d.unit * 0.8)
    d += (a := elm.Dot())
    d += elm.Resistor().down().label("$R_1$", loc="bottom")
    d += (p := elm.Dot().label("P", loc="left", ofst=0.15))
    d += elm.Resistor().down().label("$R_2$", loc="bottom")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(bat.start)
    d += elm.Line().at(a.center).right().length(d.unit * 2.2)
    d += elm.Resistor().down().label("$R_3$", loc="top")
    d += (q := elm.Dot().label("Q", loc="right", ofst=0.15))
    d += elm.Resistor().down().label("$R_4$ 未知", loc="top")
    d += elm.Line().left().tox(b.center)
    d += elm.Line().at(p.center).right().length(d.unit * 0.6)
    g = elm.Source().right().length(d.unit * 1.0)
    d += g
    d += elm.Label().at(g.center).label("G", fontsize=15)
    d += elm.Label().at((g.center[0], g.center[1] - 0.9)).label("検流計", fontsize=13)
    d += elm.Line().right().tox(q.center)
save(d)
