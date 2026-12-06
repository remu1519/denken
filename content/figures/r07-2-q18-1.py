from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Vdd().label("電源")
    d += elm.Switch().down().label("p チャネル: 切れている", loc="bottom")
    d += (out := elm.Dot())
    d += elm.Line().down().linewidth(3.5).label("n チャネル: つながる", loc="bottom")
    d += elm.Ground()
    d += elm.Line().right().at(out.center).length(d.unit / 2)
    d += elm.Dot(open=True).label("出力 0", loc="right")
    d += elm.Line().left().at(out.center).length(d.unit / 2).color("white").linewidth(0)
    d += elm.Label().label("入力 1 のとき", loc="left")
save(d)
