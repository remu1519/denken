#!/usr/bin/env bash
# 既存の解説で gist（ざっくり）がないものに、あとから gist を足す。
# 1回の claude 呼び出しで、ID の頭が同じ1回分をまとめて処理する。
#
#   scripts/add_gist.sh r08-1 h28-1     指定した回だけ
#   scripts/add_gist.sh                 gist のない解説がある回をすべて
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p work

if [ "$#" -gt 0 ]; then
  prefixes=("$@")
else
  mapfile -t prefixes < <(grep -L '^gist:' content/explanations/*.md | xargs -n1 basename | sed 's/-q[0-9]*\.md$//' | sort -u || true)
fi

for p in "${prefixes[@]}"; do
  missing=$(grep -L '^gist:' content/explanations/"$p"-q*.md 2>/dev/null | xargs -r -n1 basename | sed 's/\.md$//' | tr '\n' ' ' || true)
  [ -z "$missing" ] && continue
  echo "add_gist: $p ($missing)"
  claude -p "denken-content スキルの「ざっくりの書き方」を読んでから、次の解説ファイルそれぞれの frontmatter に gist を足してください: $missing
ファイルは content/explanations/<ID>.md です。解説本文と content/questions/<ID>.md を読んで中身を理解し、hook の行の直後に gist: | のブロックを Edit で挿入します。gist 以外は書き換えないでください。終わったら処理した ID だけを出力してください。" \
    --permission-mode acceptEdits \
    --allowedTools "Read" "Edit" "Glob" "Grep" "Skill" \
    >>"work/add_gist.log" 2>&1 || echo "add_gist: $p 失敗。work/add_gist.log を見る" >&2
done
