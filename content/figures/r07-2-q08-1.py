from figlib import circuit, save
import schemdraw.elements as elm

# 10 Hz: X_C = X_L = 5 Ω で LC 並列部が共振し、切れ目になる
with circuit() as d:
    u = d.unit
    d += elm.SourceSin().up().label("10 Hz", loc="top", ofst=0.3)
    d += elm.Resistor().right().label("$R_1$ = 20 Ω")
    d += elm.Dot()
    d.push()
    d += elm.Capacitor().down().label("5 Ω", loc="bottom").linestyle(":")
    d.pop()
    d += elm.Line().right().length(u * 0.8)
    d += elm.Dot()
    d.push()
    d += elm.Inductor2().down().label("5 Ω", loc="bottom").linestyle(":")
    d.pop()
    d += elm.Line().right().length(u * 0.8)
    d += elm.Resistor().down().label("$R_2$ = 30 Ω", loc="bottom")
    d += elm.Line().left().length(u * 0.8)
    d += elm.Dot()
    d += elm.Line().left().length(u * 0.8)
    d += elm.Dot()
    d += elm.Line().left()
    d += elm.Label().at((u * 1.4, -0.7)).label("C と L の電流が打ち消し合い、並列部は ∞")
    d += elm.Label().at((u * 1.4, -1.3)).label("電流は $R_1$ と $R_2$ の直列 50 Ω だけを通る")
save(d)
