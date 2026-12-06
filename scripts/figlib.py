"""図の Python ファイルから import する共通設定。

content/figures/<name>.py の書き方:

    from figlib import circuit, plot, save
    import schemdraw.elements as elm

    with circuit() as d:                 # 回路図
        d += elm.BatteryCell().up().label("6 V")
        d += elm.Capacitor().right().label("$C_1$")
    save(d)

    fig, ax = plot()                     # グラフ
    ax.plot([0, 1, 2], [0, 1, 4])
    save(fig)

文字は SVG の中で線に変換するので、見る端末のフォントに左右されない。
背景は透明。線と文字は黒で描く。ダークモードではサイト側で反転する。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib
import matplotlib.font_manager

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import schemdraw  # noqa: E402

schemdraw.use("matplotlib")

plt.rcParams.update({
    "svg.fonttype": "path",
    "font.family": ["IPAexGothic", "IPAGothic", "Noto Sans CJK JP", "Hiragino Sans", "sans-serif"],
    "mathtext.fontset": "cm",
    "font.size": 13,
    "axes.unicode_minus": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.transparent": True,
})

JP_FONT = next(
    (f for f in ["IPAexGothic", "IPAPGothic", "IPAGothic", "Noto Sans CJK JP", "Hiragino Sans"]
     if any(f == x.name for x in matplotlib.font_manager.fontManager.ttflist)),
    "sans-serif",
)
plt.rcParams["font.family"] = [JP_FONT, "sans-serif"]

OUT = Path(os.environ.get("FIG_OUT", Path(sys.argv[0]).with_suffix(".svg")))
PREVIEW = os.environ.get("FIG_PREVIEW")


def circuit(**kw) -> schemdraw.Drawing:
    d = schemdraw.Drawing(show=False, **kw)
    d.config(fontsize=14, unit=2.5, lw=1.6, font=JP_FONT)
    return d


def plot(w: float = 5.0, h: float = 3.2):
    fig, ax = plt.subplots(figsize=(w, h))
    return fig, ax


def save(obj) -> None:
    if isinstance(obj, schemdraw.Drawing):
        obj.draw(show=False)
        fig = obj.fig.fig if hasattr(obj.fig, "fig") else plt.gcf()
    else:
        fig = obj
    fig.savefig(OUT, format="svg", bbox_inches="tight", pad_inches=0.05)
    if PREVIEW:
        fig.savefig(PREVIEW, format="png", dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)
