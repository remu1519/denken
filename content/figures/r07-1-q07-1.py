from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    # S 開
    d += elm.BatteryCell().up()
    d += elm.Label().at((-0.8, u / 2)).label("$E$", fontsize=16)
    d += elm.Resistor().right().label("2 Ω", loc="top")
    d += elm.Resistor().down().label("10 Ω", loc="bottom")
    d += elm.Line().left()
    d += elm.Label().at((u / 2, -0.9)).label("S 開: 合計 12 Ω", fontsize=15)
    # S 閉
    x0 = u * 2.0
    d += elm.BatteryCell().up().at((x0, 0))
    d += elm.Label().at((x0 - 0.8, u / 2)).label("$E$", fontsize=16)
    d += elm.Resistor().right().label("2 Ω", loc="top")
    d += elm.Resistor().down().label("$10\\,/\\!/\\,R$ = 2 Ω", loc="bottom")
    d += elm.Line().left()
    d += elm.Label().at((x0 + u / 2, -0.9)).label("S 閉: 合計 4 Ω", fontsize=15)
save(d)
