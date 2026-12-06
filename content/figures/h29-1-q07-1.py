from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    r1 = elm.Resistor().up().label("$R_1$ = 1 Ω", loc="top")
    d += r1
    d += elm.CurrentLabel(top=False, length=1.0, ofst=0.6).at(r1).label("$I$ = 6 A")
    d += elm.Line().right().length(d.unit * 0.4)
    d += elm.BatteryCell().right().reverse().label("12 V")
    d += elm.Line().right().length(d.unit * 0.4)
    d += elm.Resistor().down().label("はしご全体\n1 Ω", loc="bottom")
    d += elm.Line().left().length(d.unit * 1.8)
save(d)
