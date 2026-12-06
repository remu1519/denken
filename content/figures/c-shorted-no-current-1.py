from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot().label("A", loc="left")
    d.push()
    d += elm.Line().up().length(d.unit / 2)
    d += elm.Resistor().right().label("R  電流 0")
    d += elm.Line().down().length(d.unit / 2)
    d.pop()
    d += elm.Line().right().label("導線  抵抗 0", loc="bottom").linewidth(3)
    d += elm.Dot().label("B", loc="right")
save(d)
