from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("a", loc="left")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Capacitor().right().label("$C_1$ = 1 μF").label("500 V", loc="bottom")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Capacitor().right().label("$C_{23}$ = 2 μF").label("250 V", loc="bottom")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Dot(open=True).label("b", loc="right")
save(d)
