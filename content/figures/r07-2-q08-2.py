from figlib import circuit, save
import schemdraw.elements as elm

# 10 MHz: X_C はほぼ 0 で短絡、R_1 だけが残る
with circuit() as d:
    u = d.unit
    d += elm.SourceSin().up().label("10 MHz", loc="top", ofst=0.3)
    d += elm.Resistor().right().label("$R_1$ = 20 Ω")
    d += elm.Dot()
    d.push()
    d += elm.Line().down().linewidth(4)
    d.pop()
    d += elm.Line().right().length(u * 0.8)
    d.push()
    d += elm.Inductor2().down().linestyle(":")
    d.pop()
    d += elm.Line().right().length(u * 0.8)
    d += elm.Resistor().down().label("$R_2$", loc="bottom").linestyle(":")
    d += elm.Line().left().length(u * 1.6)
    d += elm.Dot()
    d += elm.Line().left()
    d += elm.Label().at((u * 1.4, u * 0.5)).label("C ≒ 導線", fontsize=13)
    d += elm.Label().at((u * 1.3, -0.7)).label("C が L と $R_2$ を短絡し、$R_1$ = 20 Ω だけが残る")
save(d)
