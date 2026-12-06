from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("$E$", loc="bottom")
    d += elm.Resistor().right().label("$R_1$")
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().label("$R_2$\n電流 0", loc="bottom")
    d += elm.Dot()
    d += elm.Line().left()
    d.pop()
    d += elm.Line().right().length(d.unit * 0.8)
    d += elm.Line().down().linewidth(4).label("$L$ は導線", loc="bottom")
    d += elm.Line().left().length(d.unit * 0.8)
    d += elm.Arrow().at((d.unit * 0.25, d.unit + 0.9)).right().length(d.unit * 0.5).label("$E/R_1$", ofst=0.1)
save(d)
