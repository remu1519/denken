from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("5 V")
    w = elm.Line().right().length(d.unit * 0.9)
    d += w
    d += elm.CurrentLabel(top=True, length=0.9).at(w).label("$I_1$")
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().label("200 Ω", loc="bottom")
    d += elm.Dot()
    d.pop()
    r1 = elm.Resistor().right().label("150 Ω", loc="bottom")
    d += r1
    d += elm.CurrentLabel(top=True, length=0.9).at(r1).label("$I'$")
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().label("100 Ω", loc="bottom")
    d += elm.Dot()
    d.pop()
    r2 = elm.Resistor().right().label("150 Ω", loc="bottom")
    d += r2
    d += elm.CurrentLabel(top=True, length=0.9).at(r2).label("$I_2$")
    d += elm.Resistor().down().label("200 Ω", loc="bottom")
    d += elm.Line().left().length(d.unit * 2.9)
save(d)
