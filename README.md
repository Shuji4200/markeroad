# マーケの道筋 サイト一式

- `docs/` … 公開用のページ。GitHub Pagesでは、このフォルダを公開元に選ぶ。
- `source/` … 作り直すための元。

## 公開前にすること
1. `source/config.json` の `name`（媒体名）、`name_en`（英語の媒体名）、 `base_url`（例 https://example.jp/）を入れる。
2. `source/` で `python3 build.py` を実行すると `docs/` が作り直される。
`base_url` は独自ドメイン https://markeroad.com/ （2026-12-28から）。作り直すと `CNAME` も一緒に書き出され、GitHub Pages がこのドメインで公開する。`CNAME` を消すとドメインが外れるので注意。空にすると検索に出ない設定（noindex）に戻る。ドメインの行き先（DNS）はエックスサーバーの「DNSレコード設定」。SNSで出る画像は `img/og.png`。

## 直す場所
- 記事と診断の文 `content.py` / 3つの分野（FDM、広告運用、BtoBマーケ）の9記事 `content_fields.py` / 現場の型の3記事 `content_pro.py` / 記事の図解と「よくある失敗と、避け方」 `figs.py` / コラム・資料・ひな形・施策の一覧 `data.json`
- 見た目 `style.css`（手描きふうの街、桃色の面、角かっこ形の見出しのブログ型。色と書体は運営会社MICHINARIに合わせている。色は先頭の1か所） / 表紙の絵と街の絵 `il.py`（`python3 il.py` で img/ の svg をつくり直す。どの記事にどの絵を使うかは USE） / 表紙の言葉 `ec.py`（「行/行」で書く。訳は `lang/*.txt` の 〔 〕 の行） / 動き `site.js` / ページの組み立て `build.py`
- 確認用の1枚版は `python3 build.py single` → `single/`
- 写真は `photos.py`（出どころの一覧つき）。取り込んだものが `photo/` に入る

## アクセス解析
`config.json` の `ga_id` に、メディア専用の測定ID（`G-` で始まる）を入れて作り直すと、全ページにGA4のタグと、「運営と記事の約束」に説明文が入る。空ならどちらも出ない。相談とLINEのボタンは `site.js` の最後で数える（contact_click、line_click、cta_click）。

## 7つの言語
- 日本語、英語、繁体字（香港）、繁体字（台湾）、韓国語、簡体字、ベトナム語。ページ名の頭は `en` `hk` `tw` `ko` `zh` `vi`（例 `ko-check.html`、トップは `ko.html`）。日本語には付かない。
- 文は `lang/〇〇.txt` に「もとの文|訳」で入っている。改行は `⏎`、前後の空白は `_`。
- 日本語の文を直したら、6つの `lang/*.txt` の同じ行も直す。訳がない文は、`python3 build.py` のときに一覧で出る。
- 言語を足すとき: `langs.py` の `LANGS` に1行足し、`lang/〇〇.txt` を作る。切りかえメニューと検索向けの言語の印は自動で付く。
- 言語を外すとき: `LANGS` の1行を消す。
- インフルエンサー、日本でのテスト、AI検索の3記事は、外国語では海外の会社向けに書いた版（もとは英語、`data.json`）を使う。
- 外国語のトップは、日本市場参入を先に見せる。
- 訳はClaudeが作った。公開前に、その言語を母語にする人の確認がいる。

## 名前の親子関係
株式会社MICHINARI → 事業部「道筋」 → メディア「マーケの道筋」（外国語では MarkeRoad）。事業部の名前は `config.json` の `division`。外国語の表記は `lang/*.txt` の「道筋事業部」の行。

## 前の見た目
1つ前の見た目（左に題名、右に絵の表紙）は `media-v2`、その前（立体の道の絵と記事の表紙）は `media-v1`、その前（写真と大きな英語の見出し）は `michinari-v1`、「路面の文字」（オレンジと黒）は `romen-no-moji`、「銀の道」は `gin-no-michi` のブランチにある。
