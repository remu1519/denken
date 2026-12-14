from figlib import circuit, save
import schemdraw.elements as elm
import schemdraw.logic as logic

with circuit() as d:
    gates = [
        ("AND", logic.And(inputs=2)),
        ("OR", logic.Or(inputs=2)),
        ("NOT", logic.Not()),
        ("NAND", logic.Nand(inputs=2)),
        ("NOR", logic.Nor(inputs=2)),
    ]
    pos = [(0, 0), (5, 0), (10, 0), (2.5, -3.5), (7.5, -3.5)]
    for (name, g), (x, y) in zip(gates, pos):
        e = d.add(g.right().at((x, y)))
        cx = (e.in1[0] + e.out[0]) / 2
        d.add(elm.Label().at((cx, e.out[1] - 1.3)).label(name))
save(d)
