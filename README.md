# denken-feed

電験三種 理論の過去問解説とコラムを、X のタイムラインのように縦スクロールで流し読みする自分用サイト。
コンテンツは閲覧時に生成しない。公式 PDF から一度だけ生成した Markdown を git で管理し、サイトはそれを静的に表示する。

## 準備

```bash
make setup
```

Python 3.11 以上、Node.js 20 以上、生成に Claude Code の `claude` コマンドが要る。平成の古い年度のようなスキャン画像だけの PDF を読むには、日本語データ付きの tesseract も要る。

```bash
sudo apt-get install -y tesseract-ocr tesseract-ocr-jpn
```

## 使い方

1. 公式の問題 PDF と解答 PDF を `pdf/` に置く。名前は `r05-2-mondai.pdf` と `r05-2-kaitou.pdf` の形。年1回の年度は回を `1` にする
2. `make all` で抽出、解説とコラムの生成、正答照合までが走る。既にあるファイルは飛ばすので、PDF を足して再実行すれば差分だけ増える
3. `work/extract_errors.txt` と `work/review.txt` を見て、切り出しや正答の失敗は `scripts/overrides.toml` で、解説の誤りはファイルを直接直す。直した解説は `status: fixed` にする
4. `make site` で `site/dist` に静的サイトができる。`make dev` で手元確認

最初は1年分だけで読み味を確かめる。

```bash
ONLY=r05-2 LIMIT=3 scripts/generate.sh
```

1問だけ作り直すときは解説ファイルを消してから `scripts/generate.sh <id>`。

## 構成

| パス | 中身 |
| --- | --- |
| `pdf/` | 公式 PDF |
| `content/questions/` | 1問1ファイル。正答と抽出テキスト |
| `content/assets/` | 問題の切り出し画像。表示はこれを正とする |
| `content/explanations/` | 1問1ファイル。解説 |
| `content/columns/` | 1本1ファイル。コラム |
| `scripts/extract.py` | PDF から問題を切り出す |
| `scripts/generate.sh` | 未生成の分だけ `claude -p` でスキルを呼ぶ |
| `scripts/verify.py` | 正答照合と書式チェック |
| `.claude/skills/denken-content/SKILL.md` | 解説とコラムの型 |
| `site/` | Astro の閲覧サイト |
| `tests/` | 架空問題の PDF 生成と、表示確認用のサンプル |

`make sample` は架空問題の PDF を作って抽出を流し、`tests/fixtures/content` でサイトをビルドする。`content/` には触れない。

## 読み上げ

各カードのスピーカーボタンで、端末の音声合成が解説やコラムを読み上げる。1件読み終えると、フィードの次の1件へ進む。読み上げ原稿は、ビルドのときに `site/src/lib/speech.ts` が Markdown から作る。数式は「キュー イコール シー ブイ」「2分の1」のような日本語の読みに、`[V]` のような単位は「ボルト」に置き換える。読みがおかしい記号があれば、このファイルの対応表に足す。

読み上げ中は画面を消さないようにしている。画面を消すと止まる端末が多いため。

## 配信

`site/dist` を Cloudflare Pages か Vercel に置き、Cloudflare Access かパスワード保護で自分以外は見られないようにする。問題画像を含むので、リポジトリも配信も非公開にする。
