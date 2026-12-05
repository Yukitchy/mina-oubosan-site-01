# 応募さん サイトデザイン5案 見比べボード
- 案: 1〜5/index.html（tools/mk.py で生成）・共通 shared/（data.js=件数は実数・中身はサンプル, app.js=下固定5タブと4タブの中身, base.css）
- ロゴ: assets/lockup.png・icon.png = ~/mina-oubosan-logo-01/seihon の外側の白だけ抜いた透過版（tools/clear.py）
- 実測と撮影: python3 -m http.server 8796 → node tools/check.js → python3 tools/board.py

## 本番 /app/（2026-12-04 ユウキ選択: 案2 締切カウントダウン主役型）
- 公開 https://yukitchy.github.io/mina-oubosan-site-01/app/
- 中身は app/data.json だけ差し替える（rule: ok/un/ng・lv: auto/semi/off。GOは lv=auto かつ rule=ok だけ）
- 応募用プロフィールは伏せ字。実値はBot本体側に持ち、このリポジトリには入れない
- ロゴ app/img/ = ~/mina-oubosan-logo-01/seihon/*-t.png（正本の外側の白だけ抜いた透過版）
- 実測: python3 -m http.server 8796 → node tools/check-app.js（GOの動きは data.json を差し替えて試験）

## PC表示5案（2026-12-05 /pc/）
- 公開 https://yukitchy.github.io/mina-oubosan-site-01/pc/ ・案は pc/1〜5/（本番 app/ を <base> で読み、min-width:1024px の時だけCSS/JSを上書き。app/ は触らない）
- 生成: python3 tools/pc.py → pc/。撮影: python3 -m http.server 8797 → python3 tools/pc.py shot（pc/shots/*.png・pc/og.jpg）
- 案: 1カードグリッド／2リスト＋詳細／3規約判定の列／4締切カレンダー／5表形式。ナビは1・3・5が上の横タブ、2・4が左サイド
