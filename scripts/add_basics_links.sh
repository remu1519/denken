#!/usr/bin/env bash
# 解説の frontmatter に、前提になる入門シリーズの回を basics として足す。
# 1回の claude 呼び出しで、ID の頭が同じ1回分の試験をまとめて処理する。
#
#   scripts/add_basics_links.sh r08-1     指定した回だけ
#   scripts/add_basics_links.sh           basics のない解説がある回をすべて
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p work

if [ "$#" -gt 0 ]; then
  prefixes=("$@")
else
  mapfile -t prefixes < <(grep -L '^basics:' content/explanations/*.md | xargs -r -n1 basename | sed 's/-q[0-9]*\.md$//' | sort -u || true)
fi

for p in "${prefixes[@]}"; do
  missing=$(grep -L '^basics:' content/explanations/"$p"-q*.md 2>/dev/null | xargs -r -n1 basename | sed 's/\.md$//' | tr '\n' ' ' || true)
  [ -z "$missing" ] && continue
  echo "add_basics_links: $p"
  claude -p "scripts/basics_toc.yaml が入門シリーズの目次です。次の解説ファイルそれぞれについて、解くのに前提となる入門の回を1〜3個選び、frontmatter の columns の行の直後に basics: [<ID>, ...] の1行を Edit で挿入してください: $missing
ファイルは content/explanations/<ID>.md です。解説の中身を読んで、その問題を理解するのに直接要る回を選びます。content/basics/<回のID>.md が存在する回だけを使ってください。basics 以外は書き換えないでください。終わったら処理した ID だけを出力してください。" \
    --permission-mode acceptEdits \
    --allowedTools "Read" "Edit" "Glob" "Grep" \
    >>"work/add_basics_links.log" 2>&1 || echo "add_basics_links: $p 失敗。work/add_basics_links.log を見る" >&2
done
