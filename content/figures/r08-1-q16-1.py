from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    src = d.add(elm.SourceV().up().label("450 V"))
    d += elm.Line().right().length(d.unit / 3)
    a = d.add(elm.Dot())
    d.push()
    d += elm.Line().up().length(d.unit / 3)
    d += elm.MeterV().right().label("$V_1$ 18 kΩ").label("150 V, 8.33 mA", loc="bottom", ofst=0.25)
    d += elm.Line().down().length(d.unit / 3)
    b = d.add(elm.Dot())
    d.pop()
    d += elm.Line().down().length(d.unit / 3)
    d += elm.Resistor().right().label("90 kΩ, 1.67 mA", loc="bottom")
    d += elm.Line().up().length(d.unit / 3)
    d += elm.MeterV().right().at(b.center).label("$V_2$ 30 kΩ").label("300 V, 10 mA", loc="bottom", ofst=0.25)
    d += elm.Line().down().toy(src.start)
    d += elm.Line().left().tox(src.start)
save(d)
