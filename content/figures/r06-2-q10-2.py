from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("$E$", loc="bottom")
    d += elm.Resistor().right().label("6 Ω")
    d += elm.Dot().label("A", loc="top")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit / 2).linestyle(":")
    d += elm.Gap().right().length(d.unit * 0.6).label("C は切れ目", loc="top")
    d += elm.Resistor().right().label("4 Ω").linestyle(":")
    d += elm.Line().down().length(d.unit / 2).linestyle(":")
    d.pop()
    d += elm.Line().down().length(d.unit / 2)
    d += elm.Resistor().right().length(d.unit * 1.6).label("12 Ω", loc="bottom")
    d += elm.Line().up().length(d.unit / 2)
    d += elm.Dot()
    d += elm.Line().down().length(d.unit)
    d += elm.Line().left().tox(0)
save(d)
