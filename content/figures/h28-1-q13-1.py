from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    # 入力側
    d += elm.SourceSin().at((0, 0)).up().label("$v_i$ = 10 mV", loc="top")
    d += elm.Line().right().length(u * 0.9)
    d += elm.Resistor().down().label("$h_{ie}$", loc="bottom")
    d += elm.Line().left().tox(0)
    d += elm.Arrow().at((u * 0.15, u + 0.25)).to((u * 0.75, u + 0.25))
    d += elm.Label().at((u * 0.45, u + 0.7)).label("$i_b$ = 10 μA", fontsize=14)
    # 出力側
    x0 = u * 2.3
    d += elm.SourceI().at((x0, 0)).up().label("$h_{fe}i_b$", loc="top")
    d += elm.Line().right().length(u * 1.2)
    d += elm.Dot()
    d += elm.Resistor().down().label("$R_L'$ = 1 kΩ", loc="bottom")
    d += elm.Dot()
    d += elm.Line().left().tox(x0)
    d += elm.Arrow().at((x0 + u * 0.25, u + 0.25)).to((x0 + u * 0.95, u + 0.25))
    d += elm.Label().at((x0 + u * 0.6, u + 0.7)).label("1 mA", fontsize=14)
    d += elm.Line().at((x0 + u * 1.2, u)).right().length(u * 1.3)
    d += elm.Dot(open=True)
    d += elm.Line().at((x0 + u * 1.2, 0)).right().length(u * 1.3)
    d += elm.Dot(open=True)
    d += elm.Arrow().at((x0 + u * 2.5, 0.15)).to((x0 + u * 2.5, u - 0.15))
    d += elm.Label().at((x0 + u * 2.5 + 1.0, u / 2)).label("$v_o$ = 1 V", loc="right", fontsize=14)
save(d)
