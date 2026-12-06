from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Line().up().length(d.unit)
    d += elm.Resistor().right().label("$R$", loc="bottom")
    d += elm.Capacitor().down().label("$v_C = E$\nから放電", loc="bottom", ofst=0.3)
    d += elm.Line().left()
    d += elm.Label().at((d.unit + 0.35, d.unit * 0.5 + 0.45)).label("+", fontsize=16)
    d += elm.Arrow().at((d.unit * 0.2, d.unit + 1.4)).right().length(d.unit * 0.6).linestyle("--").label("充電中", ofst=0.1)
    d += elm.Arrow().at((d.unit * 0.8, d.unit + 0.6)).left().length(d.unit * 0.6).label("放電  $i(0) = E/R$", ofst=0.1)
save(d)
