from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Capacitor().up().label("$C$ = 100 μF\n1 kV", loc="top", ofst=0.3)
    d += elm.Switch(action="close").right()
    d += elm.Resistor().right().label("$R$ = 1 kΩ")
    d += elm.Line().down()
    d += elm.Line().left().length(d.unit * 2)
    d += elm.Arrow().at((d.unit * 0.4, d.unit + 0.9)).right().length(d.unit * 1.2).label("$i$", ofst=0.1)
    d += elm.Label().at((d.unit, -0.7)).label("$\\frac{1}{2}CV^2$ がすべて $R$ で熱になる", fontsize=14)
save(d)
