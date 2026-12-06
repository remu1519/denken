#!/usr/bin/env python3
"""PWA のアイコンを site/public/icons に書き出す。デザインを変えたときだけ実行する。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "public" / "icons"
BG = (29, 155, 240)  # サイトのアクセント色
FG = (255, 255, 255)
FONTS = [
    "/usr/share/fonts/opentype/ipaexfont-gothic/ipaexg.ttf",
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
]


def font(size: int) -> ImageFont.FreeTypeFont:
    for f in FONTS:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    raise SystemExit("日本語フォントが見つからない")


def icon(size: int, maskable: bool) -> Image.Image:
    scale = 4
    s = size * scale
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if maskable:
        # マスク対応アイコンは全面を塗り、文字を中央の安全領域に収める
        d.rectangle((0, 0, s, s), fill=BG)
        text_size = int(s * 0.46)
    else:
        d.rounded_rectangle((0, 0, s - 1, s - 1), radius=int(s * 0.22), fill=BG)
        text_size = int(s * 0.62)
    f = font(text_size)
    d.text((s / 2, s / 2 + s * 0.02), "電", font=f, fill=FG, anchor="mm", stroke_width=max(1, s // 160), stroke_fill=FG)
    return im.resize((size, size), Image.LANCZOS)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    icon(192, False).save(OUT / "icon-192.png")
    icon(512, False).save(OUT / "icon-512.png")
    icon(512, True).save(OUT / "maskable-512.png")
    # iOS のホーム画面は角丸を自分でかけるので、全面塗りを使う
    icon(180, True).convert("RGB").save(OUT / "apple-touch-icon.png")
    icon(48, False).save(OUT / "favicon-48.png")
    print(f"icons: {OUT}")


if __name__ == "__main__":
    main()
