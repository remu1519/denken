from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    top = u * 1.6
    # 入力端子と R1R2 の並列分
    d += elm.Dot(open=True).at((0, 0))
    d += elm.Dot(open=True).at((0, top))
    d += elm.Line().at((0, top)).right().length(u * 0.9)
    d += elm.Dot()
    d += elm.Resistor().down().length(top).label("2 kΩ", loc="bottom")
    d += elm.Dot()
    d += elm.Line().at((0, 0)).right().length(u * 0.9)
    d += elm.Label().at((-0.5, top / 2)).label("$v_i$", fontsize=16)
    # ベース経路: h_ie の下に R_E
    d += elm.Line().at((u * 0.9, top)).right().length(u * 1.1)
    d += elm.Resistor().down().length(u * 0.8).label("$h_{ie}$", loc="top")
    d += elm.Dot()
    d += elm.Resistor().down().length(u * 0.8).label("$R_E$", loc="top")
    d += elm.Dot()
    d += elm.Line().left().tox(u * 0.9)
    # 電流源: エミッタ節点へ h_fe i_b を流し込む
    x2 = u * 3.6
    d += elm.Line().at((u * 2.0, u * 0.8)).right().tox(x2)
    d += elm.SourceI().up().length(u * 0.8).reverse().label("$h_{fe}i_b$", loc="bottom")
    d += elm.Line().up().length(u * 0.3)
    d += elm.Line().right().length(u * 0.6)
    d += elm.Line().down().toy(0)
    d += elm.Line().left().tox(u * 2.0)
    # 電流の矢印
    d += elm.Arrow().at((u * 1.2, top + 0.35)).to((u * 1.8, top + 0.35))
    d += elm.Label().at((u * 1.5, top + 0.8)).label("$i_b$", fontsize=16)
    d += elm.Arrow(lw=2.6).at((u * 2.0 + 0.6, u * 0.65)).to((u * 2.0 + 0.6, u * 0.15))
    d += elm.Label().at((u * 2.0 + 1.6, u * 0.4)).label("$(1+h_{fe})i_b$", loc="right", fontsize=15)
save(d)
