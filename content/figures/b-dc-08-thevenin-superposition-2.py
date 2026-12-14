from figlib import circuit, save
import schemdraw.elements as elm

AW = dict(headwidth=0.25, headlength=0.3)


def half(d, x0, left_bat, title, i3):
    """片方の電池を導線に置き換えた回路を描く"""
    if left_bat:
        d += elm.BatteryCell().at((x0, 0)).up(2.0).reverse().label("10 [V]", loc="top", ofst=0.3)
    else:
        d += elm.Line().at((x0, 0)).up(2.0).label("短絡", loc="top", ofst=0.3)
    d += elm.Resistor().up(2.5).label("2 [Ω]", loc="top")
    d += elm.Line().right(2.0)
    d.push()
    d += elm.Arrow(**AW).down(1.0).label(i3, loc="bottom", ofst=0.2)
    d += elm.Resistor().down(2.5).label("2 [Ω]", loc="bottom")
    d += elm.Line().down(1.0)
    d.pop()
    d += elm.Line().right(2.0)
    d += elm.Resistor().down(2.5).label("2 [Ω]", loc="bottom")
    if left_bat:
        d += elm.Line().down(2.0).label("短絡", loc="bottom", ofst=0.3)
    else:
        d += elm.BatteryCell().down(2.0).label("2 [V]", loc="bottom", ofst=0.3)
    d += elm.Line().left(4.0)
    d += elm.Label().at((x0 + 2.0, 5.5)).label(title, fontsize=15)


with circuit() as d:
    half(d, 0, True, "10 [V] だけ残す", "5/3 [A]")
    d += elm.Label().at((7.0, 2.25)).label("+", fontsize=26)
    half(d, 10.0, False, "2 [V] だけ残す", "1/3 [A]")
save(d)
