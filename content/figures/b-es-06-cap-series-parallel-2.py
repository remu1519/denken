from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    bat = elm.BatteryCell().up().label("6 [V]", loc="bottom", ofst=0.3)
    d += bat
    d += elm.Line().right(1.0)
    d += elm.Capacitor().right().label("2 [μF]").label("4 [V]", loc="bottom")
    d += elm.Line().right(1.2)
    d += elm.Capacitor().right().label("4 [μF]").label("2 [V]", loc="bottom")
    d += elm.Line().right(1.0)
    d += elm.Line().down().toy(bat.start)
    d += elm.Line().left().tox(bat.start)
    d += elm.Label().at((4.7, 1.4)).label("どちらも 8 [μC]", fontsize=14)
save(d)
