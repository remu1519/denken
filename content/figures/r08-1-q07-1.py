from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += (src := elm.SourceV().up())
    d += elm.Line().right().length(u * 1.0)
    d += (top := elm.Dot())
    d.push()
    d += (r1 := elm.Resistor().down().label("$R$", loc="bottom"))
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(u * 1.4)
    d += (r2 := elm.Resistor().down().label("$R_x$", loc="bottom"))
    d += elm.Line().left().length(u * 1.4)
    d += elm.Line().left().length(u * 1.0)
    sx, sy = src.center
    d += elm.Label().at((sx - 1.0, sy)).label("$V$", fontsize=16)
    # 電流の矢印
    x0, y0 = src.end
    d += elm.Arrow(lw=1.4).at((x0 + 0.2, y0 + 0.45)).to((x0 + 1.6, y0 + 0.45)).label("$I$", loc="top")
    xr, yr = r1.start
    d += elm.Arrow(lw=1.4).at((xr - 0.45, yr - 0.4)).to((xr - 0.45, yr - 1.6)).label("$V/R$", loc="top", ofst=0.1)
    xx, yx = r2.start
    d += elm.Arrow(lw=1.4).at((xx - 0.45, yx - 0.4)).to((xx - 0.45, yx - 1.6)).label("$I - V/R$", loc="top", ofst=0.1)
save(d)
