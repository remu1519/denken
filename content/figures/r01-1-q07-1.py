from figlib import circuit, save
import schemdraw.elements as elm

u = 3
with circuit() as d:
    d += elm.BatteryCell().up().length(u).label("$V$", loc="bottom")
    d += elm.Line().right().length(u)
    d += elm.Dot()
    d.push()
    d += elm.Line().down().length(u * 0.2)
    d += elm.Dot(open=True)
    d += elm.Gap().down().length(u * 0.2)
    d += elm.Dot(open=True).label("$C$ は切れ目", loc="right", ofst=0.3)
    d += elm.Resistor().down().toy(0).label("$R_1$", loc="bottom")
    d.pop()
    d += elm.Line().right().length(u)
    d += elm.Dot()
    d.push()
    d += elm.Line().down().length(u * 0.4).linewidth(4).label("$L$ は導線", loc="bottom")
    d += elm.Resistor().down().length(u * 0.6).label("$R_2$", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(u)
    d += elm.Resistor().down().length(u).label("$R_3$", loc="bottom")
    d += elm.Line().left().length(u * 3)
save(d)
