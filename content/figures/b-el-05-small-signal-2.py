from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    G = 0.0
    T = 3.0
    xi, xb, xs, xl = 0.0, 3.0, 6.0, 8.6
    # 入力側
    d += elm.SourceSin().endpoints((xi, G), (xi, T)).label("$v_i$", loc="bottom")
    d += elm.Line().endpoints((xi, T), (xb, T))
    d += elm.Resistor().endpoints((xb, T), (xb, G)).label("$h_{ie}$", loc="bottom")
    d += elm.Line().endpoints((xi, G), (xs, G))
    # 出力側
    d += elm.SourceI().endpoints((xs, G), (xs, T)).reverse().label("$h_{fe}\\,i_b$", loc="top")
    d += elm.Line().endpoints((xs, T), (xl, T))
    d += elm.Resistor().endpoints((xl, T), (xl, G)).label("$R_L$", loc="bottom")
    d += elm.Line().endpoints((xs, G), (xl, G))
    # 電流
    d += elm.Arrow(lw=1.2).at((xi + 0.9, T + 0.35)).right().length(1.0)
    d += elm.Label().at((xi + 1.4, T + 0.8)).label("$i_b$", fontsize=15)
    d += elm.Label().at((xb, T + 0.35)).label("B", fontsize=13)
    d += elm.Label().at((xs, T + 0.35)).label("C", fontsize=13)
    d += elm.Label().at(((xb + xs) / 2, G - 0.4)).label("E", fontsize=13)
    d += elm.Label().at((xl + 1.4, T / 2)).label("$v_o$", fontsize=15)
    d += elm.Label().at((xl + 1.4, T - 0.4)).label("+", fontsize=13)
    d += elm.Label().at((xl + 1.4, G + 0.4)).label("−", fontsize=13)
save(d)
