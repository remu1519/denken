from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += (left := elm.Dot().label("電源", loc="left"))
    d += elm.Resistor().theta(45).label("$R_1$ = 3 kΩ", loc="top")
    d += (top := elm.Dot())
    d += elm.RBox().theta(-45).label("$R_4 + R_{ac}$ = 6 kΩ", loc="top")
    d += (right := elm.Dot().label("c 電源", loc="right"))
    d += elm.RBox().theta(-135).label("$R_{bc} + R_x$", loc="bottom")
    d += (bot := elm.Dot())
    d += elm.Resistor().theta(135).label("$R_2$ = 2 kΩ", loc="bottom")
    d += elm.Line().at(top.center).to(bot.center).linestyle("--")
    d += elm.Label().at((top.center[0] - 0.75, (top.center[1] + bot.center[1]) / 2 + 0.35)).label("検流計 0 A")
save(d)
