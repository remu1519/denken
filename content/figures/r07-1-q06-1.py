from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("10 V", loc="bottom")
    d += elm.Resistor().right().label("$R_0$ = 22.5 Ω")
    d += elm.Dot(open=True).label("b", loc="top")
    d += elm.Line().right().length(d.unit / 2)
    d += elm.Resistor().down().label("15 Ω", loc="bottom")
    d += elm.Line().left().length(d.unit / 2)
    d += elm.Dot(open=True).label("c", loc="bottom")
    d += elm.Line().left()
save(d)
