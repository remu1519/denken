from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    u = d.unit
    d += (src := elm.SourceI().up().label("$g_m v_{gs}$", loc="bottom"))
    d += elm.Line().right().length(u * 1.2)
    d += elm.Dot()
    d.push()
    d += (rd := elm.Resistor().down().label("$r_d$", loc="bottom").linestyle("--"))
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(u * 1.4)
    d += (rl := elm.Resistor().down().label("$R_L$", loc="bottom").linewidth(3))
    d += elm.Line().left().length(u * 1.4)
    d += elm.Line().left().length(u * 1.2)
    x0, y0 = src.end
    d += elm.Arrow(lw=1.4).at((x0 + 0.3, y0 + 0.45)).to((x0 + 2.2, y0 + 0.45)).label("$g_m v_{gs}$", loc="top")
    xr, yr = rd.start
    d += elm.Arrow(lw=1.0).at((xr - 0.45, yr - 0.4)).to((xr - 0.45, yr - 1.6)).label("ほぼ 0", loc="top", ofst=0.1)
    xl, yl = rl.start
    d += elm.Arrow(lw=1.4).at((xl - 0.45, yl - 0.4)).to((xl - 0.45, yl - 1.6)).label("ほぼ全部", loc="top", ofst=0.1)
    d += elm.Arrow(lw=1.4).at((xl + 1.1, yl - 2.8)).to((xl + 1.1, yl - 0.2)).label("$v_o$", loc="bottom", ofst=0.1)
save(d)
