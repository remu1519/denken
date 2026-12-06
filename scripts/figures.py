#!/usr/bin/env python3
"""content/figures/*.py を実行して SVG を書き出す。

    python3 scripts/figures.py              ソースが SVG より新しいものだけ
    python3 scripts/figures.py <name>...    指定した図だけ。プレビュー PNG も work/figures に出す
    python3 scripts/figures.py --content-dir tests/fixtures/content   別の content を対象にする

失敗した図は名前とエラーの末尾を出し、終了コード 1 にする。
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "content" / "figures"
PREVIEW_DIR = ROOT / "work" / "figures"


def render(src: Path, preview: bool) -> str | None:
    env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"), FIG_OUT=str(src.with_suffix(".svg")), MPLBACKEND="Agg")
    if preview:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        env["FIG_PREVIEW"] = str(PREVIEW_DIR / f"{src.stem}.png")
    r = subprocess.run([sys.executable, src.name], cwd=src.parent, env=env, capture_output=True, text=True, timeout=120)
    if r.returncode != 0 or not src.with_suffix(".svg").exists():
        return (r.stderr or r.stdout).strip().splitlines()[-1:] and (r.stderr or r.stdout).strip()[-600:] or "SVG ができない"
    return None


def main() -> int:
    global FIG_DIR
    args = sys.argv[1:]
    if args[:1] == ["--content-dir"]:
        FIG_DIR = Path(args[1]).resolve() / "figures"
        args = args[2:]
    names = args
    if names:
        targets = [FIG_DIR / (n.removesuffix(".py").removesuffix(".svg") + ".py") for n in names]
    else:
        targets = [
            p for p in sorted(FIG_DIR.glob("*.py"))
            if not p.with_suffix(".svg").exists() or p.with_suffix(".svg").stat().st_mtime < p.stat().st_mtime
        ]
    failed = 0
    for src in targets:
        if not src.exists():
            print(f"figures: {src.name} がない", file=sys.stderr)
            failed += 1
            continue
        err = render(src, preview=bool(names))
        if err:
            print(f"figures: {src.stem} 失敗\n{err}", file=sys.stderr)
            failed += 1
        elif names:
            print(f"figures: {src.stem}.svg / プレビュー work/figures/{src.stem}.png")
    if not names:
        print(f"figures: 書き出し {len(targets) - failed} / 失敗 {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
