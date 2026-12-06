from figlib import circuit, save
import schemdraw.elements as elm

# 直列: どちらのコンデンサにも同じ電荷 8 μC
with circuit() as d:
    d += elm.Capacitor().right().label("$C_1$ = 4 μF\n±8 μC").label("2 V", loc="bottom")
    d += elm.Capacitor().right().label("$C_2$ = 2 μF\n±8 μC").label("4 V", loc="bottom")
    d += elm.Line().down()
    d += elm.BatteryCell().left().length(d.unit * 2).label("6 V", loc="bottom")
    d += elm.Line().up()
save(d)
