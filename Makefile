# make all     抽出 → 生成 → 照合 まで一発。何度流しても差分だけ増える
# make site    閲覧サイトを静的ビルドして site/dist に出す
# make dev     閲覧サイトの開発サーバー
# make sample  架空問題で一通り動かす。content/ には触れない

PY ?= python3

.PHONY: all extract generate verify site dev sample setup

all: extract generate verify

setup:
	$(PY) -m pip install -r requirements.txt
	cd site && npm install

extract:
	$(PY) scripts/extract.py

generate:
	scripts/generate.sh

verify:
	$(PY) scripts/verify.py

site:
	cd site && npm run build

dev:
	cd site && npm run dev

sample:
	$(PY) tests/make_sample_pdf.py work/sample/pdf
	$(PY) scripts/extract.py --pdf-dir work/sample/pdf --content-dir work/sample/content --work-dir work/sample --overrides /dev/null --force all
	$(PY) scripts/verify.py --content-dir tests/fixtures/content --work-dir work/sample --dry-run
	cd site && CONTENT_DIR=../tests/fixtures/content npm run build
