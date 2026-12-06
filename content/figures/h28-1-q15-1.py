from figlib import circuit, save
import schemdraw.elements as elm

# 断線後: c-a 間の単相回路。B' は A-C' 間を 2 つの r で結ぶ中点
with circuit() as d:
    src = d.add(elm.SourceV().up().label("$V$"))
    d += elm.Line().up()
    d += elm.Resistor().right().label("$r$")
    A = d.add(elm.Dot().label("A", loc="top"))
    d.push()
    d += elm.Resistor().down().label("$r$", loc="bottom")
    d += elm.Line().down()
    C = d.add(elm.Dot().label("C'", loc="bottom"))
    d.pop()
    d += elm.Line().right()
    d += elm.Resistor().down().label("$r$")
    d += elm.CurrentLabelInline(direction="in").at(d.elements[-1]).label("$I$")
    d += elm.Dot().label("B'", loc="right")
    d += elm.Resistor().down().label("$r$")
    d += elm.Line().left()
    d += elm.Resistor().left().tox(src.start).label("$r$", loc="bottom")
save(d)
