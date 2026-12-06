from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("12 V")
    d += elm.Line().right()
    d += elm.Capacitor().down().length(d.unit * 0.6).label("$C_1$ = 885 pF", loc="bottom")
    d += elm.Capacitor().down().length(d.unit * 0.6).label("$C_2$ = 885 pF", loc="bottom")
    d += elm.Line().left().tox(0)
    d += elm.Line().up().toy(0)
save(d)
