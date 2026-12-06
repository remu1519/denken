from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += (E := elm.BatteryCell().up().label("E = 100 V", loc="bottom"))
    d += elm.Dot()
    d.push()
    d += elm.Line().up().length(d.unit * 0.6)
    d += elm.Capacitor().right().length(d.unit * 2).label("$C_1$  40 V")
    d += elm.Line().down().length(d.unit * 0.6)
    d.pop()
    d += elm.Line().right().linewidth(3).label("$L_1$ → 導線", loc="bottom")
    d += elm.Resistor().right().label("$R_1$ = 20 Ω", loc="bottom")
    d += elm.Dot()
    d.push()
    d += elm.Line().right().length(d.unit * 0.8)
    d += elm.Capacitor().down().label("$C_2$  60 V", loc="bottom")
    d += elm.Line().left().length(d.unit * 0.8)
    d.pop()
    d += elm.Line().down().length(d.unit * 0.35).linewidth(3).label("$L_2$ → 導線", loc="bottom")
    d += elm.Resistor().down().length(d.unit * 0.65).label("$R_2$ = 30 Ω", loc="top")
    d += elm.Dot()
    d += elm.Line().left().tox(E.start)
save(d)
