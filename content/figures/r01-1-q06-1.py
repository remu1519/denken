from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("100 V")
    d += elm.Line().right().length(d.unit * 0.3)
    r10 = elm.Resistor().right().label("10 Ω で 50 V 降下", loc="bottom")
    d += r10
    d += elm.CurrentLabel(top=True, length=0.8, ofst=0.4).at(r10).label("5 A")
    d += elm.Line().right().length(d.unit * 0.3)
    d += elm.Dot()
    d.push()
    rr = elm.Resistor().down().label("$R$", loc="bottom")
    d += rr
    d += elm.CurrentLabel(top=False, length=0.8, ofst=0.5).at(rr).label("4 A")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * 1.3)
    r50 = elm.Resistor().down().label("50 Ω", loc="bottom")
    d += r50
    d += elm.CurrentLabel(top=False, length=0.8, ofst=0.5).at(r50).label("1 A")
    d += elm.Line().left().length(d.unit * 1.3)
    d += elm.Line().left().length(d.unit * 1.6)
save(d)
