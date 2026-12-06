#!/usr/bin/env python3
"""抽出スクリプトの動作確認用に、架空の問題 PDF と解答 PDF を作る。

中身はすべて架空。実際の過去問ではない。
    python3 tests/make_sample_pdf.py <出力ディレクトリ>
"""
import sys
from pathlib import Path

import pymupdf

FONT = "japan"
QUESTIONS = [
    ("問1", ["真空中に置いた平行平板コンデンサの極板間隔を 2 倍にした。",
             "電源を切り離した後に間隔を変えたとき、静電エネルギーは何倍になるか。",
             "(1) 0.5  (2) 1  (3) 2  (4) 4  (5) 8"], True),
    ("問2", ["抵抗 10 Ω と 40 Ω を並列に接続した合成抵抗の値 [Ω] として、",
             "正しいものを次のうちから一つ選べ。",
             "(1) 4  (2) 8  (3) 25  (4) 50  (5) 400"], True),
    ("問3", ["正弦波交流電圧の最大値が 141 V のとき、実効値 [V] に最も近いものを選べ。",
             "(1) 71  (2) 100  (3) 122  (4) 141  (5) 200"], False),
]


def text(page, y, s, size=11, x=56):
    page.insert_text((x, y), s, fontname=FONT, fontsize=size)


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open()

    cover = doc.new_page()
    text(cover, 120, "架空試験 理論 サンプル", 18, 150)
    text(cover, 180, "問1 から 問3 まで全問解答すること。")
    text(cover, 800, "- 1 -", 9, 290)

    page = doc.new_page()
    y = 80
    for i, (head, lines, figure) in enumerate(QUESTIONS):
        if i == 2:
            text(page, 800, "- 2 -", 9, 290)
            page = doc.new_page()
            y = 80
        text(page, y, head + "  " + lines[0])
        y += 20
        for ln in lines[1:]:
            text(page, y, ln, x=80)
            y += 20
        if figure:
            page.draw_rect(pymupdf.Rect(150, y, 400, y + 120), width=1.2)
            page.draw_line((150, y + 60), (400, y + 60), width=1.2)
            y += 140
        y += 30
    text(page, 800, "- 3 -", 9, 290)
    doc.save(out / "r99-1-mondai.pdf")

    ans = pymupdf.open()
    p = ans.new_page()
    text(p, 80, "架空試験 理論 解答", 16)
    text(p, 120, "問1  問2  問3")
    text(p, 140, "(3)  (2)  (2)")
    ans.save(out / "r99-1-kaitou.pdf")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "work/sample_pdf"))
