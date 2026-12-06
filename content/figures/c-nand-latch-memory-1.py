from figlib import circuit, save
import schemdraw.elements as elm
import schemdraw.logic as logic

with circuit() as d:
    n1 = d.add(logic.Not().right())
    n2 = d.add(logic.Not().right().at((n1.out[0] + 2.5, n1.out[1])))
    d.add(elm.Line().at(n1.out).to(n2.start).label("0", loc="top"))
    xr = n2.end[0] + 0.6
    xl = n1.start[0] - 0.6
    top = n1.start[1] + 1.6
    d.add(elm.Line().at(n2.end).to((xr, n2.end[1])).label("1", loc="top"))
    d.add(elm.Line().at((xr, n2.end[1])).to((xr, top)))
    d.add(elm.Line().at((xr, top)).to((xl, top)).label("1 が戻って左は 0 のまま", loc="top"))
    d.add(elm.Line().at((xl, top)).to((xl, n1.start[1])))
    d.add(elm.Line().at((xl, n1.start[1])).to(n1.start))
save(d)
