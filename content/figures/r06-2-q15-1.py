from figlib import circuit, save
import schemdraw.elements as elm

# Y 負荷の1相分だけを取り出した等価回路
with circuit() as d:
    d += elm.SourceSin().up().label("$\\frac{200}{\\sqrt{3}}$ ≒ 115.5 V", loc="bottom")
    top = elm.Line().right().length(d.unit / 2)
    d += top
    d += elm.CurrentLabelInline(direction="in").at(top.end).label("$I$ ≒ 23.1 A")
    d += elm.Resistor().right().label("$R$ = 3 Ω")
    d += elm.Inductor2().down().label("$X_L$ ≒ 4 Ω", loc="bottom")
    d += elm.Line().left().length(d.unit * 1.5)
save(d)
