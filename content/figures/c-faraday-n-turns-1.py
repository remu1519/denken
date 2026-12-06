from figlib import circuit, save
import schemdraw.elements as elm

with circuit() as d:
    d += elm.Dot(open=True).label("+", loc="left")
    d += elm.SourceV().down().reverse().label("1巻き目  $\\Delta\\Phi / \\Delta t$", loc="bottom")
    d += elm.SourceV().down().reverse().label("2巻き目  $\\Delta\\Phi / \\Delta t$", loc="bottom")
    d += elm.Line().down().length(d.unit / 2).linestyle(":")
    d += elm.SourceV().down().reverse().label("$N$巻き目  $\\Delta\\Phi / \\Delta t$", loc="bottom")
    d += elm.Dot(open=True).label("−", loc="left")
save(d)
