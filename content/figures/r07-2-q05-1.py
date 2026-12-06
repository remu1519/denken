from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += elm.BatteryCell().up().length(u * 2).label("$V$", loc="bottom")
    d += elm.Line().right().length(u * 0.8)
    r1 = elm.Resistor().down().label("$R_1$ = 5 Ω", loc="bottom")
    d += r1
    d += elm.CurrentLabel(top=False, length=0.8, ofst=0.6).at(r1).label("3 A")
    d += elm.Dot()
    d.push()
    r2 = elm.Resistor().down().label("$R_2$ = 4 Ω", loc="bottom")
    d += r2
    d += elm.CurrentLabel(top=False, length=0.8, ofst=0.6).at(r2).label("2 A")
    d += (b := elm.Dot())
    d.pop()
    d += elm.Line().right().length(u * 1.4)
    r3 = elm.Resistor().down().label("$R_3$ = 8 Ω", loc="bottom")
    d += r3
    d += elm.CurrentLabel(top=False, length=0.8, ofst=0.6).at(r3).label("1 A")
    d += elm.Line().left().length(u * 1.4)
    d += elm.Line().left().to((0, b.center[1]))
save(d)
