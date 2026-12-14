from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Capacitor().up().label("C", loc="bottom").label("$v_C$", loc="top")
    d += elm.Switch().right().label("S")
    w = elm.Line().right().length(2)
    d += w
    d += elm.CurrentLabelInline(direction="in").at(w.center).label("i")
    d += elm.Resistor().down().label("R", loc="bottom").label("熱になる", loc="top")
    d += elm.Line().left().tox(0)
save(d)
