from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.SourceV().up().length(d.unit * 1.4).label("起磁力 $F$")
    d += elm.Line().right().length(d.unit * 0.9)
    d += elm.Dot()
    d.push()
    d += elm.Arrow().down().length(d.unit * 0.4).linewidth(3).label("Φ ほぼ全部", loc="bottom", ofst=0.15)
    d += elm.Resistor().down().length(d.unit).label("鉄の壁\n磁気抵抗 小", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(d.unit * 1.3)
    d += elm.Line().down().length(d.unit * 0.4).linestyle(":").label("Φ ほぼ 0", loc="bottom", ofst=0.15)
    d += elm.Resistor().down().length(d.unit).label("中空部\n磁気抵抗 大", loc="bottom")
    d += elm.Line().left().length(d.unit * 1.3)
    d += elm.Line().left().length(d.unit * 0.9)
save(d)
