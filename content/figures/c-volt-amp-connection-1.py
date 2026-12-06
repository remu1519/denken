from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("$E$")
    d += elm.MeterA().right().label("$I = I_V + I_R$", ofst=0.2)
    d += (top := elm.Dot())
    d += elm.Line().right().length(d.unit * 1.4)
    d += elm.Resistor().down().label("$R$", loc="bottom")
    d += elm.Line().left().length(d.unit * 1.4)
    d += (bot := elm.Dot())
    d += elm.Line().left()
    d += elm.MeterV().at(top.center).down().to(bot.center)
    x1 = d.unit + 0.6
    x2 = d.unit * 2.4 - 1.5
    d += elm.Arrow().at((x1, d.unit * 0.8)).down().length(d.unit * 0.6)
    d += elm.Arrow().at((x2, d.unit * 0.8)).down().length(d.unit * 0.6)
    d += elm.Label().at((x1 + 0.4, d.unit * 0.5)).label("$I_V$", fontsize=16)
    d += elm.Label().at((x2 + 0.4, d.unit * 0.5)).label("$I_R$", fontsize=16)
save(d)
