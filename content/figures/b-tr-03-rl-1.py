from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.BatteryCell().up().label("E", loc="bottom")
    d += elm.Switch().right().label("S")
    d += elm.Resistor().right().label("R").label("$v_R$", loc="bottom")
    w = elm.Line().right().length(2)
    d += w
    d += elm.CurrentLabelInline(direction="in").at(w.center).label("i")
    d += elm.Inductor().down().label("L", loc="bottom").label("$v_L$", loc="top")
    d += elm.Line().left().tox(0)
save(d)
