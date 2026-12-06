from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += elm.Resistor().at((0, 0)).down().label("$R_B$ = 600 kΩ", loc="bottom")
    d += elm.Dot()
    b = d.here
    d += elm.Line().right().length(u * 1.6)
    q = elm.BjtNpn(circle=True).right().anchor("base")
    d += q
    d += elm.Resistor().at(q.emitter).down().label("$R_D$ = 1 kΩ", loc="bottom")
    d += elm.Ground()
    d += elm.Line().at(q.collector).up().length(0.3)
    d += elm.Resistor().up().label("$R_C$ = 5 kΩ", loc="bottom")
    d += elm.Line().up().length(0.4)
    d += elm.Line().left().tox(0).label("$V_{CC}$ = 12 V", loc="top")
    d += elm.Line().down().toy(0)
    d.here = b
    d += elm.Resistor().down().label("$R_A$ = 100 kΩ", loc="bottom")
    d += elm.Ground()
    d += elm.Label().at((b[0] + 0.5, b[1] + 0.35)).label("1.71 V", loc="right", fontsize=13)
    d += elm.Label().at((q.emitter[0] - 0.75, q.emitter[1] - 0.3)).label("1.11 V", fontsize=13)
    d += elm.Label().at((q.collector[0] - 0.75, q.collector[1] + 0.3)).label("6.43 V", fontsize=13)
save(d)
