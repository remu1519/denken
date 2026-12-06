from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("$V_0$ = 1000 V", loc="bottom")
    d += elm.Switch().right().label("S を開く")
    d += (top := elm.Dot())
    d += elm.Capacitor().down().label("$C_1$ 左", loc="bottom")
    d += (bot := elm.Dot())
    d += elm.Line().left().to((0, 0))
    d += elm.Line().right().at(top.center).length(d.unit)
    d += elm.Capacitor().down().label("$C_2$ 右", loc="bottom")
    d += elm.Line().left().to(bot.center)
    d += elm.Label().at((top.center[0] + d.unit * 0.5, top.center[1] + 0.7)).label("合計 $Q$ は逃げない")
save(d)
