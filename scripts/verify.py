#!/usr/bin/env python3
"""解説の答えを公式の正答と突き合わせ、書式の崩れを機械的に拾う。

問題が見つかった解説は status を ok から needs_review に書き換え、
一覧を work/review.txt に出す。fixed の解説は書き換えない。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["静電気", "電磁気", "直流回路", "交流回路", "三相交流", "過渡現象", "電子理論", "電気計測"]
SECTIONS = ["着眼点", "解き方", "ひっかけ"]
EXPLANATION_MAX = 1300
SHORT_MAX = 40
GIST_MAX = 130
POST_MAX = 200
POSTS_RANGE = (2, 7)
BASIC_POST_MAX = 240
BASIC_POSTS_RANGE = (4, 9)
FM_RE = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.S)


def read_md(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        raise ValueError("frontmatter がない")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)


def norm_answer(a: object) -> object:
    if isinstance(a, dict):
        return {str(k).strip("() ").lower(): norm_answer(v) for k, v in a.items()}
    if a is None:
        return None
    s = str(a).strip().strip("()（）")
    return int(s) if s.isdigit() else s


def visible_len(md: str) -> int:
    """本文の長さ。式は中身ではなく1文字ぶんと数える。"""
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    s = re.sub(r"\$\$.*?\$\$", "式", s, flags=re.S)
    s = re.sub(r"\$[^$\n]+\$", "式", s)
    s = re.sub(r"^#+\s.*$", "", s, flags=re.M)
    return len(re.sub(r"\s", "", s))


def figure_issues(md: str, cdir: Path) -> list[str]:
    issues = []
    for src in re.findall(r"!\[[^\]]*\]\(([^)]*)\)", md):
        if not src.startswith("figures/") or not src.endswith(".svg"):
            issues.append(f"図のパスは figures/<名前>.svg にする: {src}")
        elif not (cdir / src).exists():
            issues.append(f"図がない: {src}。python3 scripts/figures.py で書き出す")
    return issues


def math_issues(md: str) -> list[str]:
    issues = []
    if "\\(" in md or "\\[" in md:
        issues.append("\\( や \\[ の数式記法がある。$ で書く")
    rest = re.sub(r"\$\$(.*?)\$\$", lambda m: _check_tex(m.group(1), issues) or "", md, flags=re.S)
    if rest.count("$$"):
        issues.append("$$ の対応が取れていない")
    singles = re.findall(r"(?<!\\)\$", rest)
    if len(singles) % 2:
        issues.append("$ の対応が取れていない")
    for m in re.finditer(r"(?<!\\)\$([^$]+?)(?<!\\)\$", rest):
        _check_tex(m.group(1), issues)
    return issues


def _check_tex(tex: str, issues: list[str]) -> None:
    depth = 0
    for ch in re.sub(r"\\[{}]", "", tex):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                break
    if depth != 0:
        issues.append(f"波括弧の対応が取れていない: {tex.strip()[:40]}")
    if re.search(r"[（）＝＋－×÷]", tex):
        issues.append(f"式の中に全角記号がある: {tex.strip()[:40]}")


def check_explanation(path: Path, questions: dict[str, dict], columns: set[str]) -> list[str]:
    cdir = path.parent.parent
    meta, body = read_md(path)
    qid = path.stem
    issues: list[str] = []
    q = questions.get(qid)
    if q is None:
        issues.append("対応する問題ファイルがない")
    else:
        official = norm_answer(q.get("answer"))
        mine = norm_answer(meta.get("answer"))
        if official is None:
            issues.append("問題側の正答が空。overrides.toml で補う")
        elif mine != official:
            issues.append(f"答えが公式の正答と違う: 解説 {meta.get('answer')} / 正答 {q.get('answer')}")
    if meta.get("id") != qid:
        issues.append(f"id がファイル名と違う: {meta.get('id')}")
    if meta.get("field") not in FIELDS:
        issues.append(f"分野タグが一覧にない: {meta.get('field')}")
    for key in ("formula", "hook"):
        v = meta.get(key)
        if not v:
            issues.append(f"{key} が空")
        elif visible_len(str(v)) > SHORT_MAX:
            issues.append(f"{key} が {SHORT_MAX} 字を超える")
    gist = str(meta.get("gist") or "").strip()
    if not gist:
        issues.append("gist が空")
    else:
        if "$" in gist:
            issues.append("gist に数式がある")
        if visible_len(gist) > GIST_MAX:
            issues.append(f"gist が {GIST_MAX} 字を超える")
        if len(gist.splitlines()) > 3:
            issues.append("gist が3行を超える")
    heads = re.findall(r"^##\s+(.+?)\s*$", body, flags=re.M)
    if heads[:3] != SECTIONS:
        issues.append(f"見出しが 着眼点/解き方/ひっかけ の順になっていない: {heads}")
    n = visible_len(body)
    if n > EXPLANATION_MAX:
        issues.append(f"本文が長い: {n} 字")
    issues += math_issues(body + "\n" + str(meta.get("formula", "")))
    issues += figure_issues(body, cdir)
    for c in meta.get("columns") or []:
        if c not in columns:
            issues.append(f"参照先のコラムがない: {c}")
    for b in meta.get("basics") or []:
        if not (cdir / "basics" / f"{b}.md").exists():
            issues.append(f"参照先の入門がない: {b}")
    return issues


def check_column(path: Path, questions: dict[str, dict]) -> list[str]:
    meta, body = read_md(path)
    issues: list[str] = []
    if meta.get("id") != path.stem:
        issues.append(f"id がファイル名と違う: {meta.get('id')}")
    if not meta.get("title"):
        issues.append("title が空")
    if meta.get("field") not in FIELDS:
        issues.append(f"分野タグが一覧にない: {meta.get('field')}")
    posts = [p for p in re.split(r"^---\s*$", body, flags=re.M) if p.strip()]
    lo, hi = POSTS_RANGE
    if not lo <= len(posts) <= hi:
        issues.append(f"投稿数が {len(posts)}。{lo}〜{hi} にする")
    for i, p in enumerate(posts, 1):
        n = visible_len(p)
        if n > POST_MAX:
            issues.append(f"{i}投稿目が長い: {n} 字")
        issues += [f"{i}投稿目: {x}" for x in math_issues(p) + figure_issues(p, path.parent.parent)]
    for r in meta.get("related") or []:
        if r not in questions:
            issues.append(f"関連問題がない: {r}")
    return issues


def check_basic(path: Path, questions: dict[str, dict], columns: set[str]) -> list[str]:
    meta, body = read_md(path)
    issues: list[str] = []
    if meta.get("id") != path.stem:
        issues.append(f"id がファイル名と違う: {meta.get('id')}")
    title = str(meta.get("title") or "")
    if not title:
        issues.append("title が空")
    elif "$" in title:
        issues.append("title に数式がある")
    if meta.get("field") not in FIELDS:
        issues.append(f"分野タグが一覧にない: {meta.get('field')}")
    posts = [p for p in re.split(r"^---\s*$", body, flags=re.M) if p.strip()]
    lo, hi = BASIC_POSTS_RANGE
    if not lo <= len(posts) <= hi:
        issues.append(f"投稿数が {len(posts)}。{lo}〜{hi} にする")
    for i, p in enumerate(posts, 1):
        n = visible_len(p)
        if n > BASIC_POST_MAX:
            issues.append(f"{i}投稿目が長い: {n} 字")
        issues += [f"{i}投稿目: {x}" for x in math_issues(p) + figure_issues(p, path.parent.parent)]
    for r in meta.get("related") or []:
        if r not in questions:
            issues.append(f"関連問題がない: {r}")
    for c in meta.get("columns") or []:
        if c not in columns:
            issues.append(f"参照先のコラムがない: {c}")
    return issues


def set_status(path: Path, status: str) -> None:
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    fm = m.group(1)
    if re.search(r"^status:", fm, flags=re.M):
        fm = re.sub(r"^status:.*$", f"status: {status}", fm, count=1, flags=re.M)
    else:
        fm += f"\nstatus: {status}"
    path.write_text(f"---\n{fm}\n---\n{m.group(2)}", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--content-dir", type=Path, default=ROOT / "content")
    ap.add_argument("--work-dir", type=Path, default=ROOT / "work")
    ap.add_argument("--dry-run", action="store_true", help="status を書き換えない")
    args = ap.parse_args()

    cdir = args.content_dir
    questions: dict[str, dict] = {}
    for p in sorted((cdir / "questions").glob("*.md")):
        try:
            questions[p.stem] = read_md(p)[0]
        except Exception as e:  # noqa: BLE001
            print(f"{p}: {e}", file=sys.stderr)
    columns = {p.stem for p in (cdir / "columns").glob("*.md")}

    report: list[str] = []
    flagged = 0

    for p in sorted((cdir / "explanations").glob("*.md")):
        try:
            issues = check_explanation(p, questions, columns)
            status = read_md(p)[0].get("status", "ok")
        except Exception as e:  # noqa: BLE001
            issues, status = [f"読めない: {e}"], "ok"
        if not issues:
            continue
        report.append(f"[解説] {p.stem}  status={status}")
        report += [f"  - {x}" for x in issues]
        if status == "ok" and not args.dry_run:
            set_status(p, "needs_review")
            flagged += 1

    for p in sorted((cdir / "columns").glob("*.md")):
        try:
            issues = check_column(p, questions)
        except Exception as e:  # noqa: BLE001
            issues = [f"読めない: {e}"]
        if issues:
            report.append(f"[コラム] {p.stem}")
            report += [f"  - {x}" for x in issues]

    for p in sorted((cdir / "basics").glob("*.md")):
        try:
            issues = check_basic(p, questions, columns)
        except Exception as e:  # noqa: BLE001
            issues = [f"読めない: {e}"]
        if issues:
            report.append(f"[入門] {p.stem}")
            report += [f"  - {x}" for x in issues]

    missing = [q for q in questions if not (cdir / "explanations" / f"{q}.md").exists()]

    args.work_dir.mkdir(parents=True, exist_ok=True)
    out = args.work_dir / "review.txt"
    out.write_text("\n".join(report) + ("\n" if report else ""), encoding="utf-8")
    n_items = sum(1 for r in report if r.startswith("["))
    print(f"verify: 要確認 {n_items} 件 (新たに needs_review {flagged}) / 解説未作成 {len(missing)} 問")
    if report:
        print(f"  詳細: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
