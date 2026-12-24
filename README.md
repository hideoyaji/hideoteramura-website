# hideoteramura.com

寺村英雄 (テラさん) の個人サイト。2026-12 に Studio から GitHub Pages へ移した。

- 各ページ (`*.html`) は Studio の公開ページを表示した結果をそのまま保存したもの。画像・字形・見た目の指定は `assets/` にある。
- `assets/menu.js` = スマホのメニューの開け閉め。`assets/appear.js` = 画面に入ったら浮かび上がる動き。
- `tools/sync_note.py` = note の記事一覧から、はじめに (about.html) の「日々の気づき」(最新3件) とプロフィールの「プロジェクト実績」(マガジン「プロジェクト実績」) を書き換える。`.github/workflows/sync-note.yml` で毎日 6:00 (日本時間) に動く。
- お問い合わせのフォームは「フォームメーラー」の埋め込み。
- トップ (`index.html`) は 2026-12-24 からエグゼクティブ・コーチングのページ。前のトップは `about.html`。`/executive-coaching` はトップへ送る。
