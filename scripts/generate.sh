#!/usr/bin/env bash
# 解説が未作成の問題だけを列挙し、denken-content スキルで1問ずつ生成する。
#
#   scripts/generate.sh                 未生成をすべて
#   ONLY=r05-2 scripts/generate.sh      ID がこの文字列で始まる問題だけ
#   LIMIT=3 scripts/generate.sh         先頭から3問だけ。読み味の確認用
#   scripts/generate.sh r05-2-q07       指定した問題だけ。既にあれば飛ばす
#
# 生成済みのファイルには触れないので、何度流しても差分だけが増える。
set -euo pipefail
cd "$(dirname "$0")/.."

ONLY="${ONLY:-}"
LIMIT="${LIMIT:-0}"
MODEL="${MODEL:-}"

if ! command -v claude >/dev/null; then
  echo "generate: claude コマンドが見つからない" >&2
  exit 1
fi

mkdir -p content/explanations content/columns work

if [ "$#" -gt 0 ]; then
  ids=("$@")
else
  ids=()
  for q in content/questions/*.md; do
    [ -e "$q" ] || continue
    ids+=("$(basename "$q" .md)")
  done
fi

done_count=0
fail_count=0
for id in "${ids[@]}"; do
  [[ -n "$ONLY" && "$id" != "$ONLY"* ]] && continue
  [ -f "content/explanations/$id.md" ] && continue
  if [ ! -f "content/questions/$id.md" ]; then
    echo "generate: content/questions/$id.md がない" >&2
    continue
  fi
  if [ "$LIMIT" -gt 0 ] && [ "$done_count" -ge "$LIMIT" ]; then
    break
  fi

  echo "generate: $id"
  model_args=()
  [ -n "$MODEL" ] && model_args=(--model "$MODEL")
  if claude -p "denken-content スキルに従って、問題 $id の解説ファイルを書き、コラムを検討してください。作業が終わったら作ったファイルのパスだけを出力してください。" \
      "${model_args[@]}" \
      --permission-mode acceptEdits \
      --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Skill" "Bash(python3 scripts/figures.py:*)" \
      >>"work/generate.log" 2>&1 \
     && [ -f "content/explanations/$id.md" ]; then
    done_count=$((done_count + 1))
  else
    echo "generate: $id 失敗。work/generate.log を見る" >&2
    fail_count=$((fail_count + 1))
  fi
done

# スキルの中で書き出し損ねた図があれば、ここでまとめて書き出す
python3 scripts/figures.py || true

echo "generate: 生成 $done_count / 失敗 $fail_count"
