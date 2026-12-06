#!/usr/bin/env python3
"""公式の問題 PDF と解答 PDF から、問題を1問1ファイルに切り出す。

pdf/ に置くファイル名の規則:
    r05-2-mondai.pdf   令和5年度 下期 理論 問題
    r05-2-kaitou.pdf   同 解答
    h30-1-mondai.pdf   平成30年度 理論 問題。年1回の年度は回を 1 にする

出力:
    content/questions/<id>.md   frontmatter に正答、本文に抽出テキスト
    content/assets/<id>.png     問題の切り出し画像。表示はこちらを正とする
    work/extract_errors.txt     切り出しや正答読み取りに失敗したもの

既に問題ファイルがある問題は飛ばす。作り直すときは --force <id>。
切り出し範囲と正答は scripts/overrides.toml で手動指定できる。
"""
from __future__ import annotations

import argparse
import re
import sys
import tomllib
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^(?P<era>[hr])(?P<yy>\d{2})-(?P<sess>\d)-(?P<kind>mondai|kaitou)\.pdf$")
# 「問17及び問18は選択問題」のような注意書きを拾わないよう、番号の後に空白を求める
HEAD_RE = re.compile(r"^問\s*(\d{1,2})(?:\s|$)")
# ページ番号「- 1 -」と管理番号「■ T2-R 004」
FOOTER_RE = re.compile(r"^(?:[-‐ー―\s]*\d+[-‐ー―\s]*|■.*)$")
# 次のページの頭にある前の問題の続きは、選択肢か小問を含むものだけを採る
CONT_RE = re.compile(r"選べ|\(1\)|\([ab]\)")
DPI = 200
PAD = 6  # 問番号の少し上から切る (pt)


def nfkc(s: str) -> str:
    return unicodedata.normalize("NFKC", s)


@dataclass
class Exam:
    key: str  # r05-2
    era: str
    yy: int
    sess: int
    mondai: Path | None = None
    kaitou: Path | None = None

    @property
    def year_label(self) -> str:
        return f"{self.era.upper()}{self.yy}"

    @property
    def session_label(self) -> str:
        # 令和4年度から上期・下期の年2回
        if self.era == "r" and self.yy >= 4:
            return "上期" if self.sess == 1 else "下期"
        return "単回"


@dataclass
class Head:
    number: int
    page: int
    y: float


@dataclass
class Part:
    page: int  # 0 始まり
    y0: float
    y1: float


@dataclass
class Question:
    id: str
    number: int
    parts: list[Part] = field(default_factory=list)
    text: str = ""


# ---------------------------------------------------------------- 問題 PDF


def content_bounds(page: pymupdf.Page) -> tuple[float, float]:
    """ページ番号などのフッターを除いた本文の上端と下端。"""
    ys = []
    for b in page.get_text("blocks"):
        x0, y0, x1, y1, text = b[:5]
        if is_footer(text):
            continue
        ys.append((y0, y1))
    for d in page.get_drawings():
        r = d["rect"]
        # ページ外のトンボと、ページ全体を囲む枠は除く
        if not r.intersects(page.rect) or r.y0 >= page.rect.y1 or r.height >= page.rect.height * 0.9:
            continue
        ys.append((r.y0, r.y1))
    if not ys:
        return 0.0, 0.0
    return min(y for y, _ in ys), max(y for _, y in ys)


def is_footer(text: str) -> bool:
    t = nfkc(text).strip()
    return all(FOOTER_RE.match(ln.strip()) for ln in t.splitlines() if ln.strip())


def find_heads(doc: pymupdf.Document) -> list[Head]:
    """行頭の「問N」を探す。番号が1つずつ増える並びだけを採り、問1 が再び出たら数え直す。

    表紙の注意書きに出る「問1」を本番の問1で上書きするための単純な規則。
    """
    heads: list[Head] = []
    for pno, page in enumerate(doc):
        left_limit = page.rect.width * 0.3
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                text = nfkc("".join(s["text"] for s in line["spans"])).strip()
                m = HEAD_RE.match(text)
                if not m or line["bbox"][0] > left_limit:
                    continue
                n = int(m.group(1))
                if n == 1:
                    heads = [Head(1, pno, line["bbox"][1])]
                elif heads and n == heads[-1].number + 1:
                    heads.append(Head(n, pno, line["bbox"][1]))
    return heads


SECTION_RE = re.compile(r"^[AB]問題")


def section_marks(doc: pymupdf.Document) -> list[list[float]]:
    """ページごとの「A問題」「B問題」の区分見出しの上端。問題の範囲はここで切る。"""
    marks: list[list[float]] = []
    for page in doc:
        ys = []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                text = nfkc("".join(s["text"] for s in line["spans"])).strip()
                if SECTION_RE.match(text):
                    ys.append(line["bbox"][1])
        marks.append(ys)
    return marks


def clamp(parts: list[Part], marks: list[list[float]]) -> list[Part]:
    out = []
    for p in parts:
        y1 = min([p.y1] + [m - PAD for m in marks[p.page] if p.y0 + PAD * 2 < m < p.y1])
        out.append(Part(p.page, p.y0, y1))
    return out


def split_regions(doc: pymupdf.Document, heads: list[Head]) -> dict[int, list[Part]]:
    bounds = [content_bounds(p) for p in doc]
    marks = section_marks(doc)
    regions: dict[int, list[Part]] = {}
    for i, h in enumerate(heads):
        parts: list[Part] = []
        start_y = max(h.y - PAD, 0)
        if i + 1 < len(heads):
            nxt = heads[i + 1]
            if nxt.page == h.page:
                parts.append(Part(h.page, start_y, nxt.y - PAD))
            else:
                parts.append(Part(h.page, start_y, bounds[h.page][1] + PAD))
                for p in range(h.page + 1, nxt.page):
                    top, bottom = bounds[p]
                    if bottom > top:
                        parts.append(Part(p, top - PAD, bottom + PAD))
                top = bounds[nxt.page][0]
                end = min([nxt.y] + [m for m in marks[nxt.page] if m >= top - PAD]) - PAD
                if end - top > 20:
                    clip = pymupdf.Rect(0, top, doc[nxt.page].rect.width, end)
                    if CONT_RE.search(nfkc(doc[nxt.page].get_text("text", clip=clip))):
                        parts.append(Part(nxt.page, top - PAD, end))
        else:
            # 最後の問題は、続きに見えるページ (選択肢や小問を含む) がある限り後ろへつなげる
            parts.append(Part(h.page, start_y, bounds[h.page][1] + PAD))
            for p in range(h.page + 1, len(doc)):
                top, bottom = bounds[p]
                if bottom <= top or not CONT_RE.search(nfkc(doc[p].get_text("text"))):
                    break
                parts.append(Part(p, top - PAD, bottom + PAD))
        regions[h.number] = clamp(parts, marks)
    return regions


def render(doc: pymupdf.Document, parts: list[Part], out: Path) -> None:
    images = []
    for part in parts:
        page = doc[part.page]
        clip = pymupdf.Rect(0, part.y0, page.rect.width, part.y1) & page.rect
        pix = page.get_pixmap(clip=clip, dpi=DPI)
        images.append(trim_bottom(Image.frombytes("RGB", (pix.width, pix.height), pix.samples)))
    width = max(im.width for im in images)
    canvas = Image.new("RGB", (width, sum(im.height for im in images)), "white")
    y = 0
    for im in images:
        canvas.paste(im, (0, y))
        y += im.height
    canvas = trim_sides(canvas)
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, optimize=True)


def trim_bottom(im: Image.Image, margin: int = 24) -> Image.Image:
    box = im.convert("L").point(lambda v: 255 if v < 245 else 0).getbbox()
    return im.crop((0, 0, im.width, min(box[3] + margin, im.height))) if box else im


def trim_sides(im: Image.Image, margin: int = 24) -> Image.Image:
    """左右と下の余白を詰める。スマホ幅で文字を大きく見せるため。"""
    gray = im.convert("L").point(lambda v: 255 if v < 245 else 0)
    box = gray.getbbox()
    if not box:
        return im
    x0 = max(box[0] - margin, 0)
    x1 = min(box[2] + margin, im.width)
    y1 = min(box[3] + margin, im.height)
    return im.crop((x0, 0, x1, y1))


def region_text(doc: pymupdf.Document, parts: list[Part]) -> str:
    chunks = []
    for part in parts:
        page = doc[part.page]
        clip = pymupdf.Rect(0, part.y0, page.rect.width, part.y1)
        chunks.append(page.get_text("text", clip=clip, sort=True))
    text = nfkc("\n".join(chunks))
    lines = [ln.strip() for ln in text.splitlines()]
    return "\n".join(ln for ln in lines if ln and not is_footer(ln))


# ---------------------------------------------------------------- 解答 PDF

ANS_TOKEN_RE = re.compile(r"問\s*(\d{1,2})(?!\d)|\(\s*([ab])\s*\)|[(\s]([1-5])[)\s]")


def parse_answers(path: Path) -> dict[int, object]:
    """解答 PDF から {問番号: 正答} を読む。

    「問1 (3) 問2 (5)」と交互に並ぶ形と、問番号の行の下に正答の行が来る表の形の両方を試し、
    多く読めた方を採る。B問題の (a)(b) は {"a": 2, "b": 4} の形にする。
    実物の PDF で読めない年度は overrides.toml の [answers] で補う。
    """
    with pymupdf.open(path) as doc:
        table = _parse_grid(doc)
        if table:
            return table
        text = nfkc("\n".join(p.get_text("text", sort=True) for p in doc))
    tokens: list[tuple[str, object]] = []
    for m in ANS_TOKEN_RE.finditer(" " + text.replace("\n", " ") + " "):
        if m.group(1):
            tokens.append(("q", int(m.group(1))))
        elif m.group(2):
            tokens.append(("sub", m.group(2)))
        else:
            tokens.append(("a", int(m.group(3))))
    a = _parse_inline(tokens)
    b = _parse_table(tokens)
    return a if len(a) >= len(b) else b


GRID_Q_RE = re.compile(r"^(?:問(\d{1,2}))?(?:\(([ab])\))?$")


def _parse_grid(doc: pymupdf.Document) -> dict[int, object]:
    """科目ごとの列が横に並ぶ表から、一番左の科目 (理論) の列だけを位置で読む。

    「問N」の語のうち一番左に並ぶものを理論の列とし、同じ行で右隣にある 1〜5 の数字を正答とする。
    (b) の行は直前の (a) の問番号に属するものとして読む。旧形式の「(b)」だけの行や、
    令和6年度下期のように (b) の問番号が誤植されている表もこれで読める。
    """
    result: dict[int, object] = {}
    for page in doc:
        words = [(w[0], w[1], w[2], w[3], nfkc(w[4]).replace(" ", "")) for w in page.get_text("words")]
        q_words = [w for w in words if GRID_Q_RE.match(w[4]) and w[4]]
        lead = [w for w in q_words if w[4].startswith("問")]
        if len(lead) < 5:
            continue
        x_left = min(w[0] for w in lead)
        col = sorted((w for w in q_words if w[0] < x_left + 50), key=lambda w: w[1])
        last_a: int | None = None
        for x0, y0, x1, y1, t in col:
            m = GRID_Q_RE.match(t)
            yc = (y0 + y1) / 2
            cands = sorted(
                (w for w in words
                 if re.fullmatch(r"[1-5]", w[4]) and abs((w[1] + w[3]) / 2 - yc) < 4 and x1 <= w[0] < x1 + 70),
                key=lambda w: w[0],
            )
            if not cands:
                continue
            ans = int(cands[0][4])
            num = int(m.group(1)) if m.group(1) else None
            sub = m.group(2)
            if sub == "b" and last_a is not None:
                num = last_a
            if num is None:
                continue
            if sub:
                d = result.setdefault(num, {})
                if isinstance(d, dict):
                    d[sub] = ans
                last_a = num if sub == "a" else None
            else:
                result.setdefault(num, ans)
                last_a = None
    return result


def _parse_inline(tokens: list[tuple[str, object]]) -> dict[int, object]:
    result: dict[int, object] = {}
    cur: int | None = None
    sub: str | None = None
    for kind, val in tokens:
        if kind == "q":
            cur, sub = int(val), None
        elif kind == "sub" and cur is not None:
            sub = str(val)
        elif kind == "a" and cur is not None:
            if sub:
                d = result.setdefault(cur, {})
                if isinstance(d, dict) and sub not in d:
                    d[sub] = val
            elif cur not in result:
                result[cur] = val
                cur = None
    return result


def _parse_table(tokens: list[tuple[str, object]]) -> dict[int, object]:
    """問番号が連続して並び、その後に同じ数の正答が並ぶ形。"""
    result: dict[int, object] = {}
    i = 0
    while i < len(tokens):
        qs = []
        while i < len(tokens) and tokens[i][0] == "q":
            qs.append(int(tokens[i][1]))
            i += 1
        ans = []
        while i < len(tokens) and tokens[i][0] == "a":
            ans.append(tokens[i][1])
            i += 1
        if len(qs) >= 2 and len(ans) >= len(qs):
            for q, a in zip(qs, ans):
                result.setdefault(q, a)
        if not qs and not ans:
            i += 1
    return result


# ---------------------------------------------------------------- 本体


def load_overrides(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open("rb") as f:
        return tomllib.load(f)


def collect_exams(pdf_dir: Path) -> list[Exam]:
    exams: dict[str, Exam] = {}
    for p in sorted(pdf_dir.glob("*.pdf")):
        m = NAME_RE.match(p.name)
        if not m:
            print(f"skip: ファイル名の規則に合わない {p.name}", file=sys.stderr)
            continue
        key = f"{m['era']}{m['yy']}-{m['sess']}"
        ex = exams.setdefault(key, Exam(key, m["era"], int(m["yy"]), int(m["sess"])))
        setattr(ex, m["kind"], p)
    return list(exams.values())


def write_question(path: Path, meta: dict, body: str) -> None:
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False).strip()
    path.write_text(f"---\n{fm}\n---\n{body}\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf-dir", type=Path, default=ROOT / "pdf")
    ap.add_argument("--content-dir", type=Path, default=ROOT / "content")
    ap.add_argument("--work-dir", type=Path, default=ROOT / "work")
    ap.add_argument("--overrides", type=Path, default=ROOT / "scripts" / "overrides.toml")
    ap.add_argument("--force", action="append", default=[], metavar="ID", help="既存でも作り直す問題 ID。all で全部")
    args = ap.parse_args()

    qdir = args.content_dir / "questions"
    adir = args.content_dir / "assets"
    qdir.mkdir(parents=True, exist_ok=True)
    adir.mkdir(parents=True, exist_ok=True)
    args.work_dir.mkdir(parents=True, exist_ok=True)

    ov = load_overrides(args.overrides)
    region_ov = {r["id"]: r for r in ov.get("region", [])}
    answer_ov = ov.get("answers", {})

    errors: list[str] = []
    written = skipped = 0

    for ex in collect_exams(args.pdf_dir):
        if not ex.mondai:
            errors.append(f"{ex.key}: 問題 PDF がない")
            continue
        answers: dict[int, object] = {}
        if ex.kaitou:
            answers = parse_answers(ex.kaitou)
        else:
            errors.append(f"{ex.key}: 解答 PDF がない")
        for k, v in answer_ov.get(ex.key, {}).items():
            answers[int(k)] = dict(v) if isinstance(v, dict) else v

        with pymupdf.open(ex.mondai) as doc:
            heads = find_heads(doc)
            if not heads:
                errors.append(f"{ex.key}: 問番号が1つも見つからない")
                continue
            regions = split_regions(doc, heads)
            numbers = sorted(set(regions) | {int(i.rsplit("q", 1)[1]) for i in region_ov if i.startswith(ex.key + "-q")})

            for n in numbers:
                qid = f"{ex.key}-q{n:02d}"
                qpath = qdir / f"{qid}.md"
                if qpath.exists() and qid not in args.force and "all" not in args.force:
                    skipped += 1
                    continue
                if qid in region_ov:
                    parts = [Part(p["page"] - 1, p["y0"], p["y1"]) for p in region_ov[qid]["parts"]]
                else:
                    parts = regions[n]
                try:
                    render(doc, parts, adir / f"{qid}.png")
                except Exception as e:  # noqa: BLE001
                    errors.append(f"{qid}: 切り出し失敗 {e}")
                    continue
                answer = answers.get(n)
                if answer is None:
                    errors.append(f"{qid}: 正答が読み取れない。overrides.toml の [answers.{ex.key}] に書く")
                meta = {
                    "id": qid,
                    "year": ex.year_label,
                    "session": ex.session_label,
                    "number": n,
                    "image": f"assets/{qid}.png",
                    "answer": answer,
                    "field": None,
                }
                write_question(qpath, meta, region_text(doc, parts))
                written += 1

            last = heads[-1].number
            if last < 18:
                errors.append(f"{ex.key}: 問{last} までしか見つからない。理論は通常 問18 まで")

    err_path = args.work_dir / "extract_errors.txt"
    err_path.write_text("".join(e + "\n" for e in errors), encoding="utf-8")
    print(f"extract: 書き出し {written} / 既存で飛ばし {skipped} / エラー {len(errors)}")
    if errors:
        print(f"  詳細: {err_path.relative_to(ROOT) if err_path.is_relative_to(ROOT) else err_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
