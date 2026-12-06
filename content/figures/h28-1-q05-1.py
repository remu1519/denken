from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("$E$ = 9 V")
    d += elm.Resistor().right().label("$r/4$ = 0.025 Ω")
    d += elm.Resistor().down().label("$R$ = 0.5 Ω", loc="bottom")
    d += elm.Line().left()
save(d)
