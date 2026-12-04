# 見比べボード。python3 tools/board.py（先に node tools/check.js で shots/ を撮る）
import html
from PIL import Image
U='https://yukitchy.github.io/mina-oubosan-site-01/'
T=[('cand','候補'),('apply','応募'),('won','当選品'),('set','設定')]
for n in range(1,6):
    for t in ['dash']+[k for k,_ in T]:
        im=Image.open(f'shots/{n}-{t}.png').convert('RGB');im.resize((390,844),Image.LANCZOS).save(f'shots/{n}-{t}.jpg',quality=82)
og=Image.new('RGB',(1200,630),'#FBF7F2')
for i in range(5):
    im=Image.open(f'shots/{i+1}-dash.png').convert('RGB').resize((216,467),Image.LANCZOS);og.paste(im,(24+i*234,82))
og.save('shots/og.jpg',quality=85)
A=[
(1,'数字ドーンの管理型','いちばん上に「応募済み 0／50件」を76pxで置き、その下に50マスのメーターを敷く。続けて結果待ち・当選・候補の3マス、Botの稼働状況、結果待ち一覧、締切が近い候補の順で並べる。','上限50件の残りを毎回まず確かめたい人'),
(2,'締切カウントダウン主役型','応募できる候補のうち締切がいちばん近い1件を、赤い札に「7日」の大きな数字で載せる。応募ボタンつき。下に禁止を除いた候補をD-◯の札で近い順に並べ、件数とBotの状態は最後に小さく置く。','締切の取りこぼしを0にしたい人'),
(3,'当選を祝うゲーム型','赤い帯に獲得賞品の合計額と走る応募さん。50マスの応募スタンプカード、金の点線で囲った「当選の棚」、締切が近い候補を横に流れるカードで見せる。応募するほど画面が埋まっていく作り。','毎日開く理由がほしい人。当選の手応えを楽しみたい人'),
(4,'台帳リスト型','見出しの下に4列の帳簿欄（応募済み／結果待ち／当選／候補）。規約チェックの内訳を1本の帯（OK・未確認・禁止）で見せ、結果待ちと締切が近い候補を罫線の表で並べる。','台帳の中身を表で一気に確かめたい人'),
(5,'ミニマル型','白地と細い数字だけ。応募済みを細い書体で大きく、残りは同じ形の行で縦に並べる。赤は締切7日以内の日数と、選んでいるタブの下線だけに使う。','飾りを嫌う人。情報は全部あるが静か'),
]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}をスマホで開く →</a>
<div class="subs">{''.join(f'<a href="{n}/#{k}" target="_blank" rel="noopener"><img src="shots/{n}-{k}.jpg" alt="案{n} {l}タブ" loading="lazy"><span>{l}</span></a>' for k,l in T)}</div></div>
<div class="ph"><iframe src="{n}/" title="案{n} ダッシュボード" loading="lazy"></iframe></div></article>''' for n,t,d,u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>応募さん サイトデザイン5案 | 見比べボード</title>
<meta property="og:title" content="応募さん サイトデザイン5案"><meta property="og:description" content="応募ダッシュボードと5タブの実物モックで、方向性の違う5案を比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#221916;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1180px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #221916}}
header>img{{width:150px;display:block}}.tag{{display:inline-block;background:#221916;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
.lg{{height:40px;display:block;margin:12px 0 4px}}h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:6px 0 12px}}
.say{{background:#fff;border:2px solid #221916;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#221916;border-left:0}}
.brief{{display:grid;grid-template-columns:1fr 1.7fr 1.3fr .8fr;border-bottom:1px solid #221916}}.brief div{{padding:14px 16px 14px 0;font-size:14px}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
.sw{{display:inline-block;width:12px;height:12px;border:1px solid #221916;vertical-align:-1px;margin-right:4px}}
article{{display:grid;grid-template-columns:1fr 330px;gap:40px;padding:40px 0;border-bottom:1px solid #221916}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;color:#C4021C}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
.u{{color:#6E695F;border-top:2px solid #221916;padding-top:12px}}.op{{display:block;text-align:center;background:#221916;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#C4021C}}
.subs{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:20px}}.subs a{{color:#221916;text-decoration:none;font-size:13px;font-weight:700;text-align:center}}
.subs img{{width:100%;display:block;border:2px solid #221916;border-radius:12px;margin-bottom:4px}}
.ph{{width:330px;height:676px;border:10px solid #221916;border-radius:44px;overflow:hidden;background:#221916;box-shadow:0 0 0 2px #221916}}
.ph iframe{{width:390px;height:800px;border:0;border-radius:34px;transform:scale(.796);transform-origin:0 0;display:block;background:#fff}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:900px){{article{{grid-template-columns:1fr}}.ph{{margin:0 auto}}header{{display:block}}header>img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><img class="lg" src="assets/lockup.png" alt="応募さん"><h1>サイトデザイン 5案</h1>
<p class="say">承認済みの5タブ構成で、方向性の違う5案を作りました。右のスマホ枠は本物のページなので、下のメニューを押せば5タブとも動きます。色はロゴ案1「走る応募さん」の正本から拾った赤・金・墨の3色だけで、ロゴは正本の外側の白だけを抜いた透過版をそのまま載せています。どの番号で本実装に進むか教えてください。</p></div></header>
<div class="brief"><div><b>対象</b>懸賞応募Bot「応募さん」</div><div><b>タブ</b>ダッシュボード／候補／応募／当選品／設定（下固定）</div><div><b>色</b><i class="sw" style="background:#C4021C"></i>#C4021C <i class="sw" style="background:#D09B1F"></i>#D09B1F <i class="sw" style="background:#221916"></i>#221916</div><div><b>本実装</b>番号が決まってから</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>件数は12/4時点の実数です（応募0件・候補台帳23件＝規約OK 3／禁止 3／未確認 17・試験運用の上限50件）。懸賞の名前・賞品・締切はサンプルです。</li><li>応募と当選品はまだ0件なので、空の状態をそのまま見せています。灰色の「見本」の行は、応募後にどう並ぶかを示すためのものです。</li><li>規約で禁止の候補は取り消し線と「対象外」で表示し、締切一覧には出しません。スイッチやボタンは押せますが保存はしません。</li></ul></div>
</div></body></html>''')
print('ok')
