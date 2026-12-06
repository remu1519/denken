from figlib import circuit, save
import schemdraw.elements as elm
import schemdraw.logic as logic

with circuit() as d:
    g1 = d.add(logic.Nand(inputs=2).right())
    d.add(elm.Line().left().at(g1.in2).length(1.0))
    d.add(elm.Label().label("入力1 = 1", loc="left"))
    g2 = d.add(logic.Nand(inputs=2).right().anchor("in1").at((g1.out[0] + 3.0, g1.out[1])))
    d.add(elm.Line().at(g1.out).to(g2.in1).label("0", loc="top"))
    d.add(elm.Line().left().at(g2.in2).length(1.0))
    d.add(elm.Label().label("入力2 = 1", loc="left"))
    xr = g2.out[0] + 0.5
    d.add(elm.Line().right().at(g2.out).length(1.2))
    d.add(elm.Label().label("出力 1", loc="right"))
    d.add(elm.Dot().at((xr, g2.out[1])))
    top = g1.in1[1] + 1.5
    xl = g1.in1[0] - 0.5
    d.add(elm.Line().at((xr, g2.out[1])).to((xr, top)))
    d.add(elm.Line().at((xr, top)).to((xl, top)).label("1 が戻る", loc="top"))
    d.add(elm.Line().at((xl, top)).to((xl, g1.in1[1])))
    d.add(elm.Line().at((xl, g1.in1[1])).to(g1.in1))
save(d)
