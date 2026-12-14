from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    bat = elm.BatteryCell().up().label("6 [V]", loc="bottom", ofst=0.3)
    d += bat
    d += elm.Line().right(4.0)
    d.push()
    d += elm.Capacitor().down().toy(bat.start).label("2 [μF]", loc="bottom", ofst=0.2).label("12 [μC]", loc="top", ofst=0.2)
    d.pop()
    d += elm.Line().right(4.0)
    d += elm.Capacitor().down().toy(bat.start).label("4 [μF]", loc="bottom", ofst=0.2).label("24 [μC]", loc="top", ofst=0.2)
    d += elm.Line().left().tox(bat.start)
save(d)
