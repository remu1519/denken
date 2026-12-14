from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("+", loc="left")
    d += elm.Resistor().right().length(d.unit * 1.6).label("倍率器 $R_m$", ofst=0.25) \
        .label("$V - V_v$", loc="bottom", ofst=0.25)
    d += elm.Dot()
    d += elm.MeterV().right().length(d.unit * 1.6).label("電圧計 $r_v$", ofst=0.25) \
        .label("$V_v$", loc="bottom", ofst=0.25)
    d += elm.Dot(open=True).label("−", loc="right")
    d += elm.CurrentLabel(top=True, length=1.0, ofst=1.4).at((d.unit * 1.6, 0)).right() \
        .label("同じ電流 $I$")
save(d)
