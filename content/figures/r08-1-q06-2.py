from figlib import circuit, save
import schemdraw.elements as elm

# 並列: 電荷が合わさって 16 μC、容量は和の 6 μF
with circuit() as d:
    d += (a := elm.Dot())
    d.push()
    d += elm.Line().up().length(d.unit / 2)
    d += elm.Capacitor().right().label("$C_1$ = 4 μF  +8 μC")
    d += elm.Line().down().length(d.unit / 2)
    d.pop()
    d += elm.Line().down().length(d.unit / 2)
    d += elm.Capacitor().right().label("$C_2$ = 2 μF  +8 μC", loc="bottom")
    d += elm.Line().up().length(d.unit / 2)
    d += (b := elm.Dot())
    d += elm.Gap().at((a.center[0], a.center[1] - d.unit * 0.8)).right().length(d.unit).label("合計 16 μC, 6 μF")
    d += elm.Gap().at((a.center[0], a.center[1] - d.unit * 0.98)).right().length(d.unit).label("$V$ = 16 ÷ 6 = 8/3 V")
save(d)
