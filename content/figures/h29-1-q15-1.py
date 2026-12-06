from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot().label("電源", loc="top")
    d += elm.RBox().theta(-135).label("$\\dot{Z}_1$", loc="top")
    d += (left := elm.Dot())
    d += elm.Resistor().theta(-45).label("$R_2$", loc="bottom")
    d += elm.Dot().label("電源", loc="bottom")
    d += elm.RBox().theta(45).label("$\\dot{Z}$", loc="bottom")
    d += (right := elm.Dot())
    d += elm.Resistor().theta(135).label("$R_3$", loc="top")
    d += elm.Line().at(left.center).to(right.center).linestyle("--")
    d += elm.Label().at(((left.center[0] + right.center[0]) / 2, left.center[1] - 0.4)).label("D")
    d += elm.Label().at(((left.center[0] + right.center[0]) / 2, left.center[1] - 2.6)).label("$\\dot{Z}_1 = R_1$ と $C_1$ の並列")
save(d)
