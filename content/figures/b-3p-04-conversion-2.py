from figlib import circuit, save
import schemdraw.elements as elm

# 1相分の単相回路: 相電圧 V/√3 の電源、Z_Δ/3 の負荷、中性線で戻る
with circuit() as d:
    w = d.unit * 1.2
    d += elm.SourceSin().up().label("相電圧\n$V/\\sqrt{3}$", loc="top", ofst=0.3)
    d += elm.Line().right().length(w)
    d += elm.ResistorIEC().down().label("$Z_Y = Z_\\Delta/3$", loc="bottom", ofst=0.3)
    d += elm.Line().left().length(w).label("中性線", loc="bottom")
    d += elm.Arrow().at((w * 0.25, d.unit + 0.35)).right().length(1.3).label("線電流 $I$", loc="top")
save(d)
