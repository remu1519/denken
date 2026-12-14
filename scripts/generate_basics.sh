#!/usr/bin/env bash
# 入門シリーズを scripts/basics_toc.yaml の順に、ファイルのないものだけ書く。
#
#   scripts/generate_basics.sh                 未作成をすべて、目次順に
#   FIELD=静電気 scripts/generate_basics.sh    この分野だけ
#   scripts/generate_basics.sh b-dc-03-ohm     指定した回だけ
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p content/basics work
FIELD="${FIELD:-}"

if [ "$#" -gt 0 ]; then
  ids=("$@")
else
  mapfile -t ids < <(FIELD="$FIELD" python3 -c '
import os, yaml
for e in yaml.safe_load(open("scripts/basics_toc.yaml")):
    if not os.environ["FIELD"] or e["field"] == os.environ["FIELD"]:
        print(e["id"])
')
fi

done_count=0
fail_count=0
for id in "${ids[@]}"; do
  [ -f "content/basics/$id.md" ] && continue
  echo "basics: $id"
  if claude -p "denken-basics スキルに従って、入門シリーズの $id を書いてください。作業が終わったら作ったファイルのパスだけを出力してください。" \
      --permission-mode acceptEdits \
      --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Skill" "Bash(python3 scripts/figures.py:*)" \
      >>"work/generate_basics.log" 2>&1 \
     && [ -f "content/basics/$id.md" ]; then
    done_count=$((done_count + 1))
  else
    echo "basics: $id 失敗。work/generate_basics.log を見る" >&2
    fail_count=$((fail_count + 1))
  fi
done
echo "basics: 生成 $done_count / 失敗 $fail_count"
