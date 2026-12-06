from figlib import circuit, save
import schemdraw.elements as elm

# Y に直した 1 相ぶん: 相電圧 V/√3 に X_L/3 と X_C が並列
with circuit() as d:
    w = d.unit * 1.6
    d += elm.SourceSin().up().label("$V/\\sqrt{3}$", loc="top", ofst=0.3)
    d += elm.Line().right().length(w)
    d += elm.Dot()
    d.push()
    d += elm.Inductor2().down().label("$X_L/3$", loc="bottom", ofst=0.3)
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(w)
    d += elm.Capacitor().down().label("$X_C = 10$ Ω", loc="bottom", ofst=0.3)
    d += elm.Line().left().length(2 * w)
    for x, s in [(w, "$\\sqrt{3}I_L$"), (2 * w, "$I_C$")]:
        d += elm.Arrow().at((x - 0.6, d.unit - 0.3)).down().length(0.8)
        d += elm.Label().at((x - 0.75, d.unit - 1.4)).label(s, halign="right")
save(d)
