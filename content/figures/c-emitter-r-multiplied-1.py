from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    top = u * 1.6
    d += elm.Dot(open=True).at((0, 0))
    d += elm.Dot(open=True).at((0, top))
    d += elm.Label().at((-0.5, top / 2)).label("$v_b$", fontsize=16)
    d += elm.Line().at((0, top)).right().length(u * 1.0)
    d += elm.Resistor().down().length(u * 0.8).label("$h_{ie}$", loc="bottom")
    d += elm.Resistor().down().length(u * 0.8).label("$(1+h_{fe})R_E$", loc="bottom")
    d += elm.Line().left().tox(0)
    d += elm.Arrow().at((u * 0.25, top + 0.35)).to((u * 0.85, top + 0.35))
    d += elm.Label().at((u * 0.55, top + 0.8)).label("$i_b$ だけ", fontsize=15)
save(d)
