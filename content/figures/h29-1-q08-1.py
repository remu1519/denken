from figlib import circuit, save
import schemdraw.elements as elm

# 並列の R1, R2 を合成抵抗 R にまとめた等価回路
with circuit() as d:
    d += elm.SourceSin().up().label("100 V")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Inductor2().right().label("$X$ = 4 Ω").label("$I$ = 20 A →", loc="bottom")
    d += elm.Line().right().length(d.unit / 3)
    d += elm.Resistor().down().label("$R$ = 3 Ω", loc="bottom")
    d += elm.Line().left().tox(0)
save(d)
