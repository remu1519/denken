from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += elm.BatteryCell().at((0, 0)).up().length(u * 1.6).label("$V_{CC}$ = 5 V", loc="bottom")
    d += elm.Line().right().length(u)
    d += elm.Resistor().down().length(u).label("$R_B$\n4.3 V", loc="bottom")
    d += elm.Dot()
    d += elm.Label().at((u + 0.3, u * 0.6)).label("ベース", loc="right", fontsize=13)
    d += elm.Line().down().length(u * 0.6).label("$V_{BE}$ = 0.7 V", loc="bottom")
    d += elm.Line().left().length(u)
    d += elm.Arrow().at((u - 0.5, u * 1.45)).to((u - 0.5, u * 0.95))
    d += elm.Label().at((u - 1.6, u * 1.2)).label("$I_B$ = 4.8 μA", fontsize=14)
save(d)
