from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    q = elm.BjtNpn(circle=True).at((0, 0)).right().anchor("base")
    d += q
    xb = -2.0
    xc = q.collector[0]
    xv = xc + 3.0
    Y = q.collector[1] + 3.2
    G = q.emitter[1] - 1.0
    # ベース側
    d += elm.Line().endpoints(q.base, (xb, 0))
    d += elm.Resistor().endpoints((xb, 0), (xb, Y - 0.4)).label("$R_B$", loc="top")
    d += elm.Line().endpoints((xb, Y - 0.4), (xb, Y))
    d += elm.Line().endpoints((xb, Y), (xv, Y))
    # コレクタ側
    d += elm.Line().endpoints(q.collector, (xc, q.collector[1] + 0.4))
    d += elm.Resistor().endpoints((xc, q.collector[1] + 0.4), (xc, Y - 0.2)).label("$R_C$", loc="bottom")
    d += elm.Line().endpoints((xc, Y - 0.2), (xc, Y))
    # 電源
    ym = (Y + G) / 2
    d += elm.Line().endpoints((xv, Y), (xv, ym + 0.5))
    d += elm.BatteryCell().endpoints((xv, ym + 0.5), (xv, ym - 0.5)).label("$V_{CC}$", loc="bottom")
    d += elm.Line().endpoints((xv, ym - 0.5), (xv, G))
    d += elm.Line().endpoints((xv, G), (xc, G))
    d += elm.Line().endpoints(q.emitter, (xc, G))
    d += elm.Ground().at((xc, G))
    # 電流の矢印
    d += elm.Arrow(lw=1.2).at((xb + 0.7, Y - 0.9)).down().length(1.2)
    d += elm.Label().at((xb + 1.4, Y - 1.5)).label("$I_B$ 小", fontsize=15)
    d += elm.Arrow(lw=3.5).at((xc + 0.8, Y - 0.9)).down().length(1.6)
    d += elm.Label().at((xc + 1.55, Y - 1.7)).label("$I_C$ 大", fontsize=15)
    d += elm.Arrow(lw=3.5).at((xc + 0.45, q.emitter[1] - 0.05)).down().length(0.8)
    d += elm.Label().at((xc + 1.9, q.emitter[1] - 0.45)).label("$I_E = I_B + I_C$", fontsize=14)
    # 端子名
    d += elm.Label().at((q.base[0] - 0.4, q.base[1] + 0.3)).label("B", fontsize=13)
    d += elm.Label().at((xc - 0.35, q.collector[1] + 0.1)).label("C", fontsize=13)
    d += elm.Label().at((xc - 0.35, q.emitter[1] - 0.1)).label("E", fontsize=13)
save(d)
