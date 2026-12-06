from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("25 V")
    d += elm.Resistor().up().label("20 Ω")
    d += elm.Line().right()
    d += elm.Dot()
    d.push()
    d += elm.Line().right()
    d += elm.Resistor().down().length(d.unit * 2).label("10 Ω", loc="bottom")
    d += elm.Line().left()
    d.pop()
    d += elm.Resistor().down().length(d.unit * 2).label("10 Ω", loc="bottom")
    d += elm.Dot()
    d += elm.Line().left()
save(d)
