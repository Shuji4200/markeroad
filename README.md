# マーケの道筋 サイト一式

- `site/` … 公開用。中身をそのままサーバーに置く。
- `source/` … 作り直すための元。

## 公開前にすること
1. `source/config.json` の `name`（媒体名）、`name_en`（英語の媒体名）、 `base_url`（例 https://example.jp/）を入れる。
2. `source/` で `python3 build.py` を実行すると `site/` ができる。
`base_url` が空の間は、検索に出ない設定（noindex）のまま。入れると外れ、サイトマップも出る。

## 直す場所
- 記事と診断の文 `content.py` / コラム・資料・ひな形・施策の一覧 `data.json`
- 見た目 `style.css`（銀の道。色は先頭の1か所）/ 表紙 `ec.py`（言葉と絵の一覧）/ 表紙の絵 `covers.mjs`（`node covers.mjs` で `img/road-*.webp` を作り直す。playwright-core と Chrome がいる）/ 回る立体 `road.js`（three.js 0.170、MIT。`three-LICENSE.txt`）/ 動き `site.js` / ページの組み立て `build.py`
- 確認用の1枚版は `python3 build.py single` → `single/`
- 写真は `photos.py`（出どころの一覧つき）。取り込んだものが `photo/` に入る

## 英語版
- 日本語のページと同じ形で、`en-〇〇.html`（トップは `en.html`）が自動でできる。右上のボタンで、同じページの日本語と英語を行き来する。
- 英文は `en/pages.txt` と `en/menu.txt` に「日本語|英語」で入っている。改行は `⏎`、前後の空白は `_`。
- 日本語の文を直したら、同じ行の左側と英文も直す。英文がない文は、`python3 build.py` のときに一覧で出る。
- インフルエンサー、日本でのテスト、AI検索の3記事は、海外の会社向けに書いた英語記事（`data.json`）を使う。
- 英語の媒体名は `config.json` の `name_en`。
