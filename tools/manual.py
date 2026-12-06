# 手動応募タブ 見た目5案。python3 tools/manual.py → manual/1〜5/index.html と manual/index.html（ボード）
# 各案は本番 app/index.html をそのまま写し、<base> で app/ の app.css・app.js・data.json を読む。TABS に「手動応募」を足して V.man を案ごとに差し替える（app/ は触らない）
# 撮影と実測: repo ルートで python3 -m http.server 8798 → node tools/check-manual.js（manual/shots/*.png と manual/og.jpg）
import html, os, re
E = html.escape
U = 'https://yukitchy.github.io/mina-oubosan-site-01/manual/'

# ---- 5案共通 ----
CSS0 = r'''
@media (max-width:1023px){#nav{grid-template-columns:auto repeat(6,1fr)}}
.ck{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:13px;font-weight:700;cursor:pointer;white-space:nowrap}
.ck input{appearance:none;-webkit-appearance:none;margin:0;flex:none;width:26px;height:26px;border:2px solid var(--ink);background:#fff;cursor:pointer}
.ck input:checked{background:var(--ink) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='square'%3E%3Cpath d='M5 12l5 5 9-10'/%3E%3C/svg%3E") center/18px no-repeat}
.ck input:focus-visible,.fm:focus-visible{outline:3px solid var(--gd);outline-offset:2px}
.fm{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:0 14px;background:var(--r);color:#fff;font-weight:900;font-size:14px;text-decoration:none;white-space:nowrap}
.fm::after{content:"";width:9px;height:9px;border:solid currentColor;border-width:2px 2px 0 0;transform:rotate(45deg);margin-left:2px}
.mm{color:var(--r);font-size:12px;font-weight:700;line-height:1.5}
.dn .fm{background:transparent;color:var(--sub);border:1.5px solid var(--line)}
'''
JS0 = r'''
history.replaceState=((r)=>(a,b,u)=>r(a,b,location.pathname+u))(history.replaceState.bind(history));
if(!location.hash)history.replaceState(0,'','#man');
TABS.splice(3,0,['man','手動応募']);
I.man='<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>';
// 応募したチェックは端末の localStorage だけ（data.json の need が「応募済み」で始まるものは最初から済み扱い）
const MK='oubosan-manual',mget=()=>JSON.parse(localStorage.getItem(MK)||'{}');
const mDone=c=>!!mget()[c.name]||/^応募済み/.test(c.need||'');
// ponytail: data.json に賞品・応募者の欄がまだ無いので JAしまねだけボード内で補う。本実装で data.json に prize/who を足す
const MEMO={'JAしまね 懸賞生活（12月）原木乾椎茸':'icchan のみ・1回まで'};
const memo=c=>MEMO[c.name]||(c.need&&!/^応募済み|reCAPTCHA/.test(c.need)?c.need:''); // 全件共通の理由（reCAPTCHA）は出さず、その件だけの注意を赤で出す
// 手で応募する分 = 半自動・応募フォームのURLあり・締切内。締切が近い順、済みは下へ
const MAN=()=>{const l=C.filter(c=>c.lv==='semi'&&c.url&&live(c)).sort((a,b)=>a.dl.localeCompare(b.dl));return{todo:l.filter(c=>!mDone(c)),done:l.filter(mDone)}};
const WDN='日月火水木金土',wdn=s=>{const[y,m,d]=s.split('-').map(Number);return WDN[new Date(y,m-1,d).getDay()]};
const left=c=>{const d=day(c.dl);return d===0?'今日まで':'あと'+d+'日'};
const fm=(c,t='フォームを開く')=>`<a class="fm" href="${esc(c.url)}" target="_blank" rel="noopener">${t}</a>`;
const ck=(c,t='応募した')=>`<label class="ck"><input type="checkbox" data-man="${C.indexOf(c)}"${mDone(c)?' checked':''}${/^応募済み/.test(c.need||'')?' disabled':''}><span>${t}</span></label>`;
document.addEventListener('change',e=>{const i=e.target.dataset&&e.target.dataset.man;if(i==null)return;const o=mget(),n=C[i].name;
 if(e.target.checked)o[n]=TODAY.toISOString().slice(0,10);else delete o[n];localStorage.setItem(MK,JSON.stringify(o));draw()});
'''

A = []
A.append((1, '締切リスト', '候補タブと同じ締切の札を左に置き、右にフォームを開くボタンと「応募した」を縦に積む。応募した分は「応募した」の見出しの下へまとめて薄くする。いまの画面と同じ並びで覚え直しが要らない。', r'''
.mr{flex:none;display:flex;flex-direction:column;align-items:stretch;gap:2px}
.mr .ck{justify-content:center}
.sec.dn .dl{opacity:.5}
@media (min-width:1024px){main[data-tab=man] .sec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px;align-content:start}main[data-tab=man] .sec>h3{grid-column:1/-1}}
''', r'''
const r1=c=>`<div class="dl">${dtag(c)}<div class="m"><b>${esc(c.name)}</b><small>${esc(c.org)}</small>${memo(c)?`<p class="mm">${esc(memo(c))}</p>`:''}</div><div class="mr">${fm(c,'開く')}${ck(c,'済み')}</div></div>`;
V.man=()=>{const{todo,done}=MAN();return `<h2 class="ttl">手動応募</h2><p class="lead">reCAPTCHA などで自動では申し込めない分です。残り ${todo.length}件・応募した ${done.length}件</p>
<section class="sec"><h3>締切が近い順</h3>${todo.length?todo.map(r1).join(''):'<p class="empty">手で応募する分は全部済みました</p>'}</section>
${done.length?`<section class="sec dn"><h3>応募した ${done.length}件</h3>${done.map(r1).join('')}</section>`:''}`};
'''))

A.append((2, '1件ずつ', 'いちばん締切が近い1件をダッシュボードと同じ赤い札で大きく出し、「フォームを開く」と「応募した」だけを押させる。済ませると次の1件が上がってくる。残りは下に短い行で並ぶ。まとめて片付ける時に迷わない。', r'''
main[data-tab=man] .cd .acts{display:grid;grid-template-columns:1fr auto;gap:10px;margin-top:14px}
main[data-tab=man] .cd .fm{background:#fff;color:var(--r);min-height:48px;font-size:15px}
main[data-tab=man] .cd .ck{color:#fff;padding:0 4px}main[data-tab=man] .cd .ck input{border-color:#fff;background-color:transparent}
.pg{display:flex;align-items:center;gap:12px;padding:14px 0 4px;font-size:13px;font-weight:700}
.pg .br{flex:1;height:6px;background:var(--line)}.pg .br i{display:block;height:100%;background:var(--ink)}
.q2{display:grid;grid-template-columns:52px minmax(0,1fr) auto auto;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line)}
.q2 .n{font:900 15px/1.2 Archivo,"Noto Sans JP";text-align:center}.q2 .n small{display:block;font:700 12px "Noto Sans JP";color:var(--sub)}
.q2 b{font-size:14px;line-height:1.45;display:block}.q2 .fm{min-height:40px;padding:0 10px;font-size:13px;background:transparent;color:var(--ink);border:2px solid var(--ink)}
details.dn{margin-top:18px}details.dn summary{font-size:13px;font-weight:700;padding:10px 0;cursor:pointer}details.dn .q2{opacity:.5}
@media (min-width:1024px){main[data-tab=man] .w2{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:40px;align-items:start}main[data-tab=man] .cd{display:block}main[data-tab=man] .cd .big{font-size:120px}}
''', r'''
const q2=c=>{const d=day(c.dl);return `<div class="q2"><div class="n">${d===0?'今日':'D-'+d}<small>${md(c.dl)}</small></div><div><b>${esc(c.name)}</b>${memo(c)?`<span class="mm">${esc(memo(c))}</span>`:''}</div>${fm(c,'開く')}${ck(c,'済')}</div>`};
V.man=()=>{const{todo,done}=MAN(),x=todo[0],all=todo.length+done.length;
const hero=x?(()=>{const d=day(x.dl);return `<section class="cd"><p>次に手で応募する1件</p><div class="big num">${d===0?'今日<small>締切</small>':d+'<small>日</small>'}</div><h2>${esc(x.name)}</h2><p class="s">${esc(x.org)}・締切 ${md(x.dl)}（${wdn(x.dl)}）${MEMO[x.name]?'・'+esc(MEMO[x.name]):''}</p><div class="acts">${fm(x)}${ck(x)}</div></section>`})()
 :'<section class="cd"><p>手で応募する分</p><h2>全部済みました</h2></section>';
return `<h2 class="ttl">手動応募</h2><p class="lead">reCAPTCHA などで自動では申し込めない分を、1件ずつ片付けます</p><div class="w2"><div>${hero}
<div class="pg"><span class="num">${done.length} / ${all}</span><span class="br"><i style="width:${all?done.length/all*100:0}%"></i></span><span>済み</span></div></div><div>
${todo.length>1?`<section class="sec"><h3>このあと ${todo.length-1}件</h3>${todo.slice(1).map(q2).join('')}</section>`:''}
${done.length?`<details class="dn"><summary>応募した ${done.length}件</summary>${done.map(q2).join('')}</details>`:''}</div></div>`};
'''))

A.append((3, '締切でまとめる', '「3日以内」「1週間以内」「2週間以内」「それ以降」の4つの箱に分け、箱ごとにカードを並べる。今日やる分と後回しにできる分がひと目で分かれる。PCでは箱の中のカードを横に並べる。', r'''
.bk{margin-top:22px}.bk>h3{display:flex;align-items:baseline;gap:8px;font-size:15px;font-weight:900;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.bk>h3 small{font:900 15px Archivo;color:var(--sub)}.bk.hot>h3{color:var(--r);border-color:var(--r)}
.c3{display:grid;grid-template-rows:auto 1fr auto;gap:6px;padding:14px 0;border-bottom:1px solid var(--line)}
.c3 .t{display:flex;align-items:baseline;gap:8px;font-size:12px;font-weight:700;color:var(--sub)}.c3 .t b{font:900 22px/1 Archivo;color:var(--ink)}.bk.hot .c3 .t b{color:var(--r)}
.c3 h4{margin:0;font-size:15px;line-height:1.45;word-break:auto-phrase}.c3 h4 small{display:block;font-size:12px;font-weight:400;color:var(--sub)}
.c3 .f{display:flex;align-items:center;justify-content:space-between;gap:12px}
.bk.dn{opacity:.5}
@media (min-width:1024px){.bk .gr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px}}
''', r'''
const c3=c=>`<div class="c3"><div class="t"><b>${day(c.dl)===0?'今日':'D-'+day(c.dl)}</b>${md(c.dl)}（${wdn(c.dl)}）締切</div><h4>${esc(c.name)}<small>${esc(c.org)}</small>${memo(c)?`<span class="mm">${esc(memo(c))}</span>`:''}</h4><div class="f">${fm(c)}${ck(c)}</div></div>`;
const BK=[['3日以内',0,3],['1週間以内',4,7],['2週間以内',8,14],['それ以降',15,1e4]];
V.man=()=>{const{todo,done}=MAN();return `<h2 class="ttl">手動応募</h2><p class="lead">reCAPTCHA などで自動では申し込めない分です。残り ${todo.length}件・応募した ${done.length}件</p>
${BK.map(([h,a,b],i)=>{const r=todo.filter(c=>day(c.dl)>=a&&day(c.dl)<=b);return r.length?`<section class="bk${i===0?' hot':''}"><h3>${h}<small>${r.length}</small></h3><div class="gr">${r.map(c3).join('')}</div></section>`:''}).join('')||'<p class="empty">手で応募する分は全部済みました</p>'}
${done.length?`<section class="bk dn"><h3>応募した<small>${done.length}</small></h3><div class="gr">${done.map(c3).join('')}</div></section>`:''}`};
'''))

A.append((4, 'チェックリスト', '左端の大きな四角を押すと「応募した」になる、紙のやることリストの形。上に済んだ数を大きく出す。済んだ行は線で消して下へ沈む。フォームは右端の矢印から開く。', r'''
.p4{display:flex;align-items:baseline;gap:10px;padding:16px 0 12px;border-bottom:2px solid var(--ink)}
.p4 b{font:900 44px/1 Archivo}.p4 b small{font-size:20px;color:var(--sub);margin-left:4px}.p4 span{font-size:13px;font-weight:700}
.r4{display:grid;grid-template-columns:44px minmax(0,1fr) 44px;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line)}
.r4 .ck{justify-content:center}.r4 .ck input{width:30px;height:30px}.r4 .ck span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.r4 b{display:block;font-size:15px;line-height:1.45}.r4 small{display:block;font-size:12px;color:var(--sub)}.r4 small em{color:var(--ink);font-weight:700}.r4 .hot em{color:var(--r)}
.r4 .fm{width:44px;padding:0}.r4 .fm::after{margin:0 2px 0 0}
.r4.dn{opacity:.5}.r4.dn b{text-decoration:line-through}.r4.dn .fm{border:0}
@media (min-width:1024px){main[data-tab=man]>*{max-width:760px}}
''', r'''
const r4=c=>{const dn=mDone(c);return `<div class="r4${dn?' dn':''}">${ck(c)}<div><b>${esc(c.name)}</b><small class="${day(c.dl)<=3?'hot':''}"><em>${md(c.dl)}（${wdn(c.dl)}）${left(c)}</em>・${esc(c.org)}</small>${memo(c)&&!dn?`<span class="mm">${esc(memo(c))}</span>`:''}</div><a class="fm" href="${esc(c.url)}" target="_blank" rel="noopener" aria-label="${esc(c.name)} の応募フォームを開く"></a></div>`};
V.man=()=>{const{todo,done}=MAN();return `<h2 class="ttl">手動応募</h2>
<div class="p4"><b class="num">${done.length}<small>/ ${todo.length+done.length}</small></b><span>応募した</span></div>
${todo.map(r4).join('')}${done.map(r4).join('')}`};
'''))

A.append((5, '表', '済み・締切・残り・懸賞名・メモ・フォームを1行にそろえた表。スマホでは主催とメモを懸賞名の下へ回して4列にする。件数が増えても目を縦に走らせるだけで済む。', r'''
.t5{width:100%;border-collapse:collapse;font-size:14px;margin-top:10px}
.t5 th{text-align:left;font-size:12px;font-weight:700;color:var(--sub);padding:8px 6px;border-bottom:2px solid var(--ink);white-space:nowrap}
.t5 td{padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:middle}
.t5 th:first-child,.t5 td:first-child{padding-left:0;width:36px}.t5 th:last-child,.t5 td:last-child{padding-right:0;text-align:right}
.t5 .ck span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.t5 .dt{white-space:nowrap;font:900 15px/1.2 Archivo,"Noto Sans JP"}.t5 .dt small{display:block;font:700 12px "Noto Sans JP";color:var(--sub)}.t5 .hot .dt{color:var(--r)}
.t5 .nm b{display:block;line-height:1.45}.t5 .nm small{display:block;font-size:12px;color:var(--sub)}
.t5 .fm{min-height:40px;padding:0 10px;font-size:13px}
.t5 tr.dn{opacity:.5}.t5 tr.dn b{text-decoration:line-through}
.t5 .og,.t5 .me{display:none}
@media (min-width:1024px){.t5{font-size:15px}.t5 .og,.t5 .me{display:table-cell}.t5 .nm small.so{display:none}.t5 .me{font-size:13px;color:var(--r);font-weight:700;max-width:320px}.t5 td,.t5 th{padding:12px 10px}.t5 .og{color:var(--sub);font-size:13px}}
''', r'''
const r5=c=>{const d=day(c.dl),dn=mDone(c);return `<tr class="${dn?'dn':''}${d<=3?' hot':''}"><td>${ck(c)}</td><td><span class="dt">${d===0?'今日':'D-'+d}<small>${md(c.dl)}（${wdn(c.dl)}）</small></span></td>
<td class="nm"><b>${esc(c.name)}</b><small class="so">${esc(c.org)}</small>${memo(c)&&!dn?`<small class="so mm">${esc(memo(c))}</small>`:''}</td><td class="og">${esc(c.org)}</td><td class="me">${dn?'':esc(memo(c))}</td><td>${fm(c,'開く')}</td></tr>`};
V.man=()=>{const{todo,done}=MAN();return `<h2 class="ttl">手動応募</h2><p class="lead">残り ${todo.length}件・応募した ${done.length}件。締切が近い順</p>
<table class="t5"><thead><tr><th>済</th><th>締切</th><th>懸賞名</th><th class="og">主催</th><th class="me">メモ</th><th>フォーム</th></tr></thead><tbody>${todo.map(r5).join('')}${done.map(r5).join('')}</tbody></table>`};
'''))

def build():
    import json, datetime
    t = datetime.date.today().isoformat()
    N = sum(1 for c in json.load(open('app/data.json'))['cands'] if c['lv'] == 'semi' and c.get('url') and c['dl'] >= t)
    src = open('app/index.html').read()
    for n, t, d, css, js in A:
        h = src.replace('<head>', '<head><base href="../../app/">', 1)
        h = re.sub(r"<title>.*?</title>", f'<title>案{n} {E(t)} | 応募さん 手動応募タブ</title>', h, count=1)
        h = h.replace('</head>', f'<style>{CSS0}{css}</style></head>', 1)
        h = h.replace('<script src="app.js"></script>', f'<script src="app.js"></script><script>{JS0}{js}</script>', 1)
        os.makedirs(f'manual/{n}', exist_ok=True)
        open(f'manual/{n}/index.html', 'w').write(h)
    B = ''.join(f'''<section><div class="cap"><b>{n}</b><div><h2>{E(t)}</h2><p>{E(d)}</p></div><a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を触る →</a></div>
<div class="pair"><figure><figcaption>スマホ 390px</figcaption><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-sp.png" alt="案{n} スマホ" width="390" loading="lazy"></a></figure>
<figure><figcaption>PC 1440px</figcaption><a href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.png" alt="案{n} PC" width="1440" loading="lazy"></a></figure></div></section>''' for n, t, d, *_ in A)
    open('manual/index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>応募さん 手動応募タブ 5案 | 見比べボード</title>
<meta property="og:title" content="応募さん 手動応募タブ 5案"><meta property="og:description" content="reCAPTCHA などで自動では申し込めない懸賞を、手でまとめて片付けるタブ。締切リスト・1件ずつ・締切でまとめる・チェックリスト・表の5案をスマホとPCで比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#221916;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1200px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:110px 1fr;gap:24px;align-items:end;padding:28px 0 22px;border-bottom:4px solid #C4021C}}
header>img{{width:110px;display:block}}.tag{{display:inline-block;background:#221916;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:8px 0 12px}}.say{{margin:0;max-width:860px}}
section{{padding:36px 0 40px;border-bottom:1px solid #EEE7E1}}
.cap{{display:grid;grid-template-columns:64px minmax(0,1fr) 200px;gap:0 24px;align-items:start;margin-bottom:18px}}
.cap>b{{font:900 64px/.9 Archivo;color:#C4021C}}h2{{font:900 24px/1.3 "Noto Sans JP";margin:0 0 6px}}.cap p{{margin:0;font-size:14px}}
.op{{text-align:center;background:#221916;color:#fff;text-decoration:none;font-weight:700;font-size:14px;padding:12px}}.op:hover{{background:#C4021C}}
.pair{{display:grid;grid-template-columns:300px minmax(0,1fr);gap:24px;align-items:start}}
figure{{margin:0}}figcaption{{font-size:12px;font-weight:700;color:#6E655F;margin-bottom:6px}}
figure a{{display:block;border:2px solid #221916}}figure img{{display:block;width:100%;height:auto}}
.notes{{padding:28px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 6px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:700px){{header{{display:block}}header>img{{width:64px;float:left;margin:0 14px 4px 0}}.say{{clear:both;padding-top:12px}}
.cap{{display:block}}.cap>b{{font-size:48px;float:left;margin-right:12px}}h2{{font-size:20px}}.op{{display:block;margin-top:12px}}.pair{{grid-template-columns:1fr}}}}
</style></head><body><div class="w">
<header><img src="../mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>手動応募タブ 5案</h1>
<p class="say">reCAPTCHA などで自動では申し込めない懸賞を、手でまとめて片付けるタブです。下のメニューに「手動応募」を足し、並べ方を5通り作りました。本番と同じ data.json を読んでいて、各案の「触る」から実際にフォームを開いたり「応募した」を押したりできます。番号で選んでください。</p></div></header>
{B}
<div class="notes"><h3>5案に共通の決まりごと</h3><ul>
<li>載せるのは data.json の半自動のうち、応募フォームのURLがあって締切が過ぎていないものです（いま {N}件）。レシートやLINEが要るものは手で応募しても済まないので入れていません。</li>
<li>「応募した」のチェックはこの端末の localStorage だけに残ります。data.json で「応募済み」になっている分は最初から済みです。ボードで押したチェックは本番には移りません。</li>
<li>締切が近い順に並べ、済んだものは下へ沈めて薄くします。3日以内は赤か墨の札で目立たせます。</li>
<li>data.json には賞品と「誰の名前で応募するか」の欄がまだありません。JAしまねの「icchan のみ・1回まで」はボードの中だけで補っています。本実装では data.json に欄を足します。</li>
<li>下のメニューが7つになるので、スマホではダッシュボード以外の幅を均等にしました。</li></ul></div>
</div></body></html>''')
    print('ok')

if __name__ == '__main__':
    build()
