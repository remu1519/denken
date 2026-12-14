from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("12 V", loc="bottom")
    d += elm.Switch().right().label("S")
    d += elm.Resistor().right().label("2 Ω")
    d += elm.Dot()
    d.push()
    d += elm.Capacitor().down().label("C", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(2.5)
    d += elm.Resistor().down().label("4 Ω", loc="bottom")
    d += elm.Line().left().length(2.5)
    d += elm.Line().left().tox(0)
save(d)
