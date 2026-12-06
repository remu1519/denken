from figlib import circuit, save
import schemdraw.elements as elm

# 1相分の等価回路: 相電圧に R, L, C の3本が並列。L と C の電流は打ち消し合う
gap = 1.3
with circuit() as d:
    d += elm.SourceSin().up().label("115 V")
    d += elm.Line().right().length(d.unit * gap)
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().label("$R$ = 10 Ω\n11.5 A", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * gap)
    d += elm.Dot()
    d.push()
    d += elm.Inductor2().down().label("$\\omega L$ = 20 Ω\n5.77 A 遅れ", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * gap)
    d += elm.Capacitor().down().label("$1/\\omega C$ = 20 Ω\n5.77 A 進み", loc="bottom")
    d += elm.Line().left().tox(0)
save(d)
