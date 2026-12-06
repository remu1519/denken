from figlib import circuit, save
import schemdraw.elements as elm

# 重ね合わせ: 直流だけの回路と交流だけの回路に分ける
with circuit() as d:
    h = 3.0
    # 直流だけ: コンデンサは開放なので R だけが残る
    d += elm.Label().at((1.5, h + 1.0)).label("直流だけ", fontsize=15)
    d += elm.BatteryCell().up().at((0, 0)).length(h).label("100 V", loc="top")
    d += elm.Line().right().length(3.0)
    d += elm.Resistor().down().length(h).label("10 Ω", loc="bottom")
    d += elm.Line().left().length(3.0)
    d += elm.Label().at((1.5, -0.9)).label("電流 10 A", fontsize=14)

    # 交流だけ: R と C が並列
    x0 = 7.0
    d += elm.Label().at((x0 + 2.25, h + 1.0)).label("交流だけ", fontsize=15)
    d += elm.SourceSin().up().at((x0, 0)).length(h).label("100 V", loc="top")
    d += elm.Line().right().length(2.5)
    d += elm.Dot()
    d.push()
    d += elm.Resistor().down().length(h).label("10 Ω", loc="bottom")
    d += elm.Dot()
    d.pop()
    d += elm.Line().right().length(2.0)
    d += elm.Capacitor().down().length(h).label("10 Ω", loc="bottom")
    d += elm.Line().left().length(4.5)
    d += elm.Label().at((x0 + 2.25, -0.9)).label("電流 $10\\sqrt{2}$ A", fontsize=14)
save(d)
