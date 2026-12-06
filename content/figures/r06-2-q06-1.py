from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().reverse().label("4 V", loc="bottom").label(["−", "+"], loc="top", ofst=0.1)
    d += elm.Label().label("+4 V", loc="top", ofst=0.3)
    d += elm.Resistor().right().label("4 Ω")
    d += elm.Dot()
    d += elm.Label().label("$V$ = ?", loc="top", ofst=0.4)
    d.push()
    d += elm.Resistor().down().label("5 Ω", loc="bottom")
    d += elm.Dot()
    d += elm.Label().label("0 V", loc="bottom", ofst=0.3)
    d.pop()
    d += elm.Resistor().right().label("2 Ω")
    d += elm.Label().label("−2 V", loc="top", ofst=0.3)
    d += elm.BatteryCell().down().reverse().label("2 V", loc="bottom").label(["−", "+"], loc="top", ofst=0.1)
    d += elm.Line().left().length(d.unit * 2)
save(d)
