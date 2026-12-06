from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot()
    d += elm.Line().right().length(d.unit / 2)
    top = elm.Dot()
    d += top
    d.push()
    d += elm.Inductor2().right().label("$L_1$")
    d += elm.Capacitor().right().label("$C_1$")
    d += elm.Resistor().right().label("$R_1$")
    rt = elm.Dot()
    d += rt
    d.pop()
    d += elm.Line().down().length(d.unit * 0.8)
    d += elm.Capacitor().right().tox(rt.center).label("$C_0$ 電極間の容量", loc="bottom")
    d += elm.Line().up().toy(rt.center)
    d.move_from(rt.center)
    d += elm.Line().right().length(d.unit / 2)
    d += elm.Dot()
save(d)
