from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("1 V", loc="top", ofst=0.3)
    d += elm.Resistor().right().length(d.unit * 0.8).label("1 Ω")
    d += elm.Inductor2().right().length(d.unit * 0.8).label("1 H")
    d += elm.Dot()
    d.push()
    d += elm.Capacitor().right().label("2 F")
    d += elm.Resistor().down().label("1 Ω", loc="bottom")
    d += elm.Line().left()
    d.pop()
    d += elm.Line().down().linewidth(3.5)
    d += elm.Dot()
    d += elm.Line().left().length(d.unit * 1.6)
    u = d.unit
    d += elm.Label().at((u * 0.85, u * 0.62)).label("$i_L$", fontsize=18)
    d += elm.Label().at((u * 0.85, u * 0.35)).label("0 から増える")
    d += elm.Label().at((u * 2.1, u * 0.62)).label("$i_C$", fontsize=18)
    d += elm.Label().at((u * 2.1, u * 0.35)).label("1 A から減る")
    d += elm.Label().at((u * 1.6, -0.45)).label("S を閉じると左右が別の回路になる")
save(d)
