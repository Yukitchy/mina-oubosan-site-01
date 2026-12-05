# PC幅レイアウト5案。python3 tools/pc.py → pc/1〜5/index.html と pc/index.html（ボード）
# 撮影: python3 -m http.server 8797 を repo ルートで起動してから python3 tools/pc.py shot（pc/shots/*.png と pc/og.jpg）
# 各案は本番 app/ の app.css・app.js・data.json を <base> でそのまま読み、min-width:1024px の時だけ上書きする（app/ は触らない）
import html, os, subprocess, sys
E = html.escape
U = 'https://yukitchy.github.io/mina-oubosan-site-01/pc/'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# ---- 共通CSS（PCのみ）。T=上部の横タブ / S=左サイド ----
BASE = r'''
#main{padding:32px 40px 72px}
#nav{overflow:visible;gap:0}
#nav .nr{display:flex;align-items:center;gap:12px}
#nav .nd{font-size:13px;font-weight:700}
#nav .nr .help{display:grid;min-height:32px;width:32px;padding:0;opacity:1;border:2px solid var(--ink);color:var(--ink);font:900 16px/1 Archivo}
#nav .nr svg{width:16px;height:16px}
#nav .nlg{display:block;height:34px;width:auto}
.ttl{padding-top:0}
.cd{margin:0;padding:32px 36px;display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-areas:"p p" "big h2" "big s" "big b";column-gap:40px;align-content:start}
.cd>p:first-child{grid-area:p;font-size:14px}.cd .big{grid-area:big;margin-top:6px}.cd h2{grid-area:h2;align-self:end;font-size:26px}.cd .s{grid-area:s;align-self:start;font-size:14px}
.cd .hgo{grid-area:b;width:fit-content;padding:13px 28px;margin-top:16px}
.cd:not(:has(.big)) h2{grid-area:auto;grid-column:1/-1}
.seg{margin:14px 0 0;padding:0;flex-wrap:wrap}
main[data-tab=cand] .sec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px;align-content:start}
main[data-tab=cand] .sec>h3,main[data-tab=cand] .sec>.empty{grid-column:1/-1}
main[data-tab=cand] .auto{max-width:560px}
main[data-tab=apply]>*,main[data-tab=won]>*,main[data-tab=set]>*{max-width:720px}
main[data-tab=apply] .flow{max-width:560px}
'''
T = r'''
body{display:flex;flex-direction:column;min-height:100vh}
#nav{position:static;order:-1;display:flex;align-items:stretch;max-width:none;margin:0;padding:0 max(40px,calc((100vw - 1440px)/2 + 40px));background:#fff;color:var(--ink);border-bottom:2px solid var(--ink)}
#nav .nlg{align-self:center;margin-right:40px}
#nav button{flex-direction:row;gap:8px;min-height:64px;padding:0 20px;font-size:14px;letter-spacing:0}
#nav button[data-t]{box-shadow:none}#nav [aria-current=page]{box-shadow:inset 0 -4px 0 var(--r)}
#nav .nr{margin-left:auto}
#main{width:100%;max-width:1440px;margin:0 auto}
'''
S = r'''
#nav{position:fixed;top:0;left:0;bottom:0;right:auto;width:232px;max-width:none;margin:0;display:flex;flex-direction:column;align-items:stretch;padding:32px 0 24px;background:#fff;color:var(--ink);border-right:2px solid var(--ink)}
#nav .nlg{margin:0 24px 32px}
#nav button[data-t]{flex-direction:row;justify-content:flex-start;gap:12px;min-height:52px;padding:0 24px;font-size:15px;letter-spacing:0}
#nav [aria-current=page]{box-shadow:inset 4px 0 0 var(--r)}
#nav .nr{margin-top:auto;padding:0 24px}
#main{margin:0 0 0 232px;max-width:1320px}
'''

# ---- 案ごとの CSS と DASH（JS）。JSで使える: near() shown() hero(x) cnt(k) wd(s) srt(a) WD と app.js のグローバル ----
A = []

A.append((1, 'カードグリッド', '上段に締切カウントダウンの赤い札と、自動で申し込める件数・応募数などの統計を置き、下に候補をカード4列で締切順に並べる。全体を一度に眺めて、近い締切から拾いたい人に向く。', T, r'''
.top1{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:32px;align-items:stretch}
.top1 .cd{align-content:center}.top1 .cd .big{font-size:120px}
.rt{display:flex;flex-direction:column}
.rt .auto{padding:0 0 20px}.rt .auto b{font-size:56px}.rt .auto p{font-size:14px}.rt .auto small{font-size:12px}
.kp{display:grid;grid-template-columns:1fr 1fr;gap:0 24px;margin-top:auto}
.kp>div{padding:14px 0;border-bottom:1px solid var(--line);font-size:13px;color:var(--sub)}.kp>div>span{display:block;font-weight:700}
.kp b{display:block;font:900 28px/1.2 Archivo;color:var(--ink)}.kp b small{font-size:13px;font-weight:700;color:var(--sub);margin-left:2px}
.kp .rs b{font-size:15px;font-weight:700;margin-top:6px}.kp .rs i{font:900 18px Archivo;font-style:normal;margin:0 8px 0 2px}
.kp .bt b{font-size:15px;font-weight:700;margin-top:8px;display:flex;align-items:center;gap:8px}.kp .bt small{display:block;margin:0;font-weight:400;font-size:12px}
.g1{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:8px}
.g1 .dl{display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:auto 1fr auto;gap:12px;align-items:start;padding:16px;border:2px solid var(--ink)}
.g1 .dl .d{width:auto;justify-self:start;display:flex;gap:8px;align-items:baseline;padding:4px 10px}
.g1 .dl .d small{display:inline}
.g1 .dl .m b{font-size:16px}
.g1 .dl .go{width:100%}.g1 .dl .st{text-align:left;min-width:0;padding-top:10px;border-top:1px solid var(--line)}
''', r'''
DASH=()=>{const x=near(),ap=applied().length;
return `<div class="top1">${hero(x)}<div class="rt">${allGo()}<div class="kp"><div><span>応募</span><b class="num">${ap}<small>/${D.cap}件</small></b></div><div><span>候補</span><b class="num">${C.length}<small>件</small></b></div>
<div class="rs"><span>規約</span><b>OK<i>${cnt('ok')}</i>未確認<i>${cnt('un')}</i>禁止<i>${cnt('ng')}</i></b></div><div class="bt"><span>Bot</span><b><span class="dot${D.bot.on?' on':''}"></span>${D.bot.on?'稼働中':'停止中'}</b><small>${esc(D.bot.note)}</small></div></div></div></div>
<section class="sec"><h3>締切が近い順（規約で禁止のものは除く）</h3><div class="g1">${shown().map(row).join('')}</div></section>`};
'''))

A.append((2, 'リスト＋詳細ペイン', '左に締切順の候補リスト、右に選んだ1件の詳細を大きく出す。最初はいちばん近い締切の候補が選ばれ、リストを押すと右が切り替わる。1件ずつ中身を確かめてからGOを押したい人に向く。', S, r'''
.sp{display:grid;grid-template-columns:400px minmax(0,1fr);gap:56px;align-items:start}
.lp .auto{padding:0 0 16px}.lp .auto small{display:none}
.lp .sec{margin-top:18px}
.li{cursor:pointer}.li .dl{padding:12px 12px 12px 14px;gap:12px}
.li.on{background:var(--line);box-shadow:inset 4px 0 0 var(--r)}
.li .tg,.li .go,.li .st{display:none}
.dt{position:sticky;top:32px}
.dt .cd{grid-template-areas:"p p" "big h2" "big s";padding:32px 36px}.dt .cd .big{font-size:128px}.dt .cd h2{font-size:28px}
.dt .row.kv .k{width:140px}.dt .row.kv .m b{font-size:17px}.dt .row.kv .m{font-size:15px}
.dt .why{margin:16px 0 0;font-size:14px}
.dt .dact{margin-top:20px}.dt .dact .go{min-height:56px;min-width:240px;font-size:18px}.dt .dact .st{display:inline-block;text-align:left;font-size:14px;padding:12px 0}
.dt .stat{margin-top:32px}
''', r'''
let sel=null;
const why=c=>canGo(c)?'完全自動かつ規約OK。GOで申し込めます。':c.rule==='ng'?'規約で自動応募が禁止されています。':c.rule==='un'?'規約の確認が済むまでGOは出ません。':isApplied(c)?'応募済みです。':'半自動：要るものが揃うまでGOは出ません。';
const detail=c=>{const d=day(c.dl);return `<section class="cd"><p>${c===near()?'応募できる候補で いちばん近い締切':'この候補の締切まで'}</p><div class="big num">${d===0?'今日<small>締切</small>':d+'<small>日</small>'}</div><h2>${esc(c.name)}</h2><p class="s">締切 ${md(c.dl)}（${wd(c.dl)}）</p></section>
<div class="row kv"><span class="k">主催</span><span class="m"><b>${esc(c.org)}</b></span></div><div class="row kv"><span class="k">応募方法</span><span class="m"><b>${esc(c.how)}</b></span></div>
<div class="row kv"><span class="k">要るもの</span><span class="m"><b>${c.need?esc(c.need):'なし'}</b></span></div>
<div class="row kv"><span class="k">規約</span><span class="m"><b>${RULE[c.rule]}</b></span></div><div class="row kv"><span class="k">自動度</span><span class="m"><b>${LV[c.lv]}</b></span></div>
${c.note?`<div class="row kv"><span class="k">メモ</span><span class="m"><b>${esc(c.note)}</b></span></div>`:''}
<p class="why">${why(c)}</p><div class="dact">${act(c)}</div>`};
const foot=()=>`<div class="stat"><span>応募 <b>${applied().length}</b>/${D.cap}</span><span>候補 <b>${C.length}</b></span><span>OK ${cnt('ok')}・禁止 ${cnt('ng')}・未確認 ${cnt('un')}</span></div>
<div class="bot"><span class="dot${D.bot.on?' on':''}"></span>Bot ${D.bot.on?'稼働中':'停止中'}・${esc(D.bot.note)}</div>`;
DASH=()=>{const l=shown(),x=near()||l[0];if(!l.some(c=>c.name===sel))sel=x&&x.name;const c=l.find(c=>c.name===sel);
return `<div class="sp"><div class="lp">${allGo()}<section class="sec"><h3>締切が近い順（規約で禁止のものは除く）</h3>${l.map(c=>`<div class="li${c.name===sel?' on':''}" data-sel="${C.indexOf(c)}">${row(c)}</div>`).join('')}</section></div>
<div class="dt">${c?detail(c):'<p class="empty">応募できる候補はいまありません</p>'}${foot()}</div></div>`};
document.addEventListener('click',e=>{const l=e.target.closest('[data-sel]');if(!l||e.target.closest('button'))return;const c=C[l.dataset.sel];sel=c.name;
 document.querySelectorAll('.li').forEach(x=>x.classList.toggle('on',x===l));$('.dt').innerHTML=detail(c)+foot()});
'''))

A.append((3, '規約判定の列', 'GO対象・素材待ち・規約を確認中・対象外の4列に候補を縦に積み、列見出しに件数を出す。いまGOを押せるものと、止まっている理由ごとの待ちを同時に見たい人に向く。', T, r'''
.cd{grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:"big p b" "big h2 b" "big s b";align-items:center;padding:20px 28px}
.cd .big{font-size:72px;margin:0}.cd h2{font-size:22px;margin:4px 0 0;align-self:end}.cd .s{align-self:start}.cd .hgo{margin:0;align-self:center;grid-column:3}
.cd>p:first-child{grid-area:p;align-self:end}
.tb{display:flex;align-items:center;justify-content:space-between;gap:32px;margin-top:20px}.tb h3{font-size:13px;letter-spacing:.06em}.tb .auto{border:0;padding:0;gap:4px 16px;width:420px}.tb .auto small{display:none}
.cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;align-items:start;margin-top:20px}
.kc>h3{display:flex;align-items:baseline;justify-content:space-between;border-top:3px solid var(--ink);padding-top:10px;margin:0 0 4px;font-size:15px;font-weight:900;letter-spacing:0}
.kc.k-go>h3{border-top-color:var(--r)}.kc>h3 b{font:900 30px/1 Archivo}
.kc>small{display:block;font-size:12px;color:var(--sub);min-height:1.5em}
.kc .dl{display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-areas:"d a" "m m";gap:10px 8px;align-items:center;margin-top:12px;padding:12px;border:1.5px solid var(--ink)}
.kc .dl>.d{grid-area:d}.kc .dl>.m{grid-area:m}.kc .dl>:last-child{grid-area:a;justify-self:end}
.kc .dl .d{width:auto;display:flex;gap:6px;align-items:baseline;padding:3px 8px;font-size:16px}.kc .dl .d small{display:inline}
.kc .dl .st{min-width:0}
''', r'''
DASH=()=>{const x=near();
return `${hero(x)}<div class="tb"><h3>候補を規約の判定ごとに（締切が近い順・過ぎたものは除く）</h3>${allGo()}</div>
<div class="cols">${SEC.map(([k,h,f,e])=>{const r=srt(C.filter(c=>f(c)&&live(c))),[a,b]=h.split('（');
return `<section class="kc k-${k}"><h3><span>${a}</span><b class="num">${r.length}</b></h3><small>${b?b.replace('）',''):''}</small>${r.length?r.map(row).join(''):`<p class="empty">${e||'いまは0件です。'}</p>`}</section>`}).join('')}</div>`};
'''))

A.append((4, '締切カレンダー', '今日から4週間を横7日×4行の暦にして、候補を締切日の位置に置く。4週間より先の締切は暦の下に並べる。いつまでに何があるかを日付で見渡して、段取りを組みたい人に向く。', S, r'''
.tb4{display:flex;align-items:flex-end;justify-content:space-between;gap:32px;padding-bottom:16px;border-bottom:2px solid var(--ink)}
.tb4 .auto{border:0;padding:0;width:440px;gap:4px 16px}.tb4 .auto small{display:none}.tb4 .ttl{padding:0;font-size:28px}.tb4 .lead{margin:4px 0 0;font-size:14px}
.wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-left:1px solid var(--line);margin-top:16px}
.cell{border-right:1px solid var(--line);border-bottom:1px solid var(--line);min-height:92px}
.cell h4{margin:0;display:flex;justify-content:space-between;align-items:baseline;padding:7px 10px;font:900 16px Archivo;border-bottom:1px solid var(--line)}
.cell h4 small{font:700 12px "Noto Sans JP"}.cell.mt h4{color:var(--sub);font-weight:700}
.cell.hot h4{background:var(--ink);color:#fff;border-color:var(--ink)}.cell.td h4{background:var(--r);color:#fff;border-color:var(--r)}
.ci{padding:10px;border-bottom:1px solid var(--line)}.ci:last-child{border-bottom:0}.ci.n1{box-shadow:inset 3px 0 0 var(--r)}
.ci b{display:block;font-size:13px;line-height:1.5}.ci .tg{margin-top:6px}.ci .go{width:100%;min-height:36px;margin-top:8px}
.ci .st{display:block;text-align:left;min-width:0;margin-top:6px}.ci .nt{display:block;margin-top:4px;color:var(--r);font-size:12px;font-weight:700}
.later{margin-top:28px}.later h3{border-top:2px solid var(--ink);padding-top:10px}.lt{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-left:1px solid var(--line)}
.lt .ci{border-right:1px solid var(--line);border-bottom:1px solid var(--line)}.lt .ci>span{display:block;font:900 15px Archivo;margin-bottom:4px}.lt .ci>span small{font:700 12px "Noto Sans JP";margin-left:6px;color:var(--sub)}
''', r'''
DASH=()=>{const ymd=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`,l=shown(),x=near(),by={};
l.forEach(c=>(by[c.dl]=by[c.dl]||[]).push(c));
const item=(c,t)=>`<div class="ci${c===x?' n1':''}">${t||''}<b>${esc(c.name)}</b><p class="tg"><i class="lv-${c.lv}">${LV[c.lv]}</i><i class="ru-${c.rule}">${RULE[c.rule]}</i></p>${c.note?`<span class="nt">${esc(c.note)}</span>`:''}${canGo(c)||isApplied(c)||going.has(c.name)?act(c):''}</div>`;
const cells=[...Array(28)].map((_,i)=>{const d=new Date(TODAY);d.setDate(d.getDate()+i);const k=ymd(d),r=by[k]||[];
 return `<div class="cell${i===0?' td':i<=3?' hot':''}${r.length?'':' mt'}"><h4><span class="num">${d.getMonth()+1}/${d.getDate()}</span><small>${i===0?'今日':WD[d.getDay()]}</small></h4>${r.map(c=>item(c)).join('')}</div>`}).join('');
const later=l.filter(c=>day(c.dl)>=28);
return `<div class="tb4"><div><h2 class="ttl">締切カレンダー</h2><p class="lead">今日 ${TODAY.getMonth()+1}/${TODAY.getDate()}（${WD[TODAY.getDay()]}）から4週間・締切 ${l.length-later.length}件（規約で禁止のものは除く）</p></div>${allGo()}</div>
<div class="wk">${cells}</div>
${later.length?`<section class="later"><h3>4週間より先の締切</h3><div class="lt">${later.map(c=>item(c,`<span class="num">${md(c.dl)}<small>D-${day(c.dl)}</small></span>`)).join('')}</div></section>`:''}
<div class="stat"><span>応募 <b>${applied().length}</b>/${D.cap}</span><span>候補 <b>${C.length}</b></span><span>OK ${cnt('ok')}・禁止 ${cnt('ng')}・未確認 ${cnt('un')}</span><span><span class="dot${D.bot.on?' on':''}"></span> Bot ${D.bot.on?'稼働中':'停止中'}</span></div>`};
'''))

A.append((5, '表形式', '締切・残り日数・主催・応募方法・自動度・規約・要るものを1行にそろえた表。上に応募数・候補数・規約内訳・Botの状態を細い帯で出す。候補を並べて比べたい人、条件で目を走らせたい人に向く。', T, r'''
.kb{display:grid;grid-template-columns:1fr 1fr 2fr 2fr;border:2px solid var(--ink)}
.kb>div{padding:10px 16px;border-left:1px solid var(--line);display:flex;align-items:baseline;gap:12px;font-size:13px;color:var(--sub);min-height:56px}.kb>div:first-child{border-left:0}
.kb>div>span{font-weight:700;white-space:nowrap}.kb b{font:900 24px/1 Archivo;color:var(--ink)}.kb b small{font-size:13px;color:var(--sub);margin-left:2px}
.kb .rs i{font:900 16px Archivo;font-style:normal;color:var(--ink);margin:0 10px 0 3px}.kb .bt{align-items:center;flex-wrap:wrap;gap:4px 10px}.kb .bt b{font:700 14px "Noto Sans JP"}
.bar{display:flex;align-items:flex-end;justify-content:space-between;gap:32px;margin-top:28px}.bar h3{margin:0;font-size:13px}.bar .auto{border:0;padding:0;width:460px;gap:4px 16px}.bar .auto small{display:none}
.tbl{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px}
.tbl th{position:sticky;top:0;background:#fff;text-align:left;font-size:12px;font-weight:700;color:var(--sub);letter-spacing:.06em;padding:10px 12px;border-bottom:2px solid var(--ink);white-space:nowrap}
.tbl td{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:middle}
.tbl th:first-child,.tbl td:first-child{padding-left:0}.tbl th:last-child,.tbl td:last-child{padding-right:0;text-align:right}
.tbl .dt0{white-space:nowrap}.tbl .dt0 small{font-size:12px;color:var(--sub);margin-left:4px}
.tbl .dn{display:inline-block;min-width:56px;text-align:center;border:2px solid var(--ink);font:900 15px/1.2 Archivo;padding:4px 6px}.tbl .dn.hot{background:var(--ink);color:#fff}
.tbl .hw{white-space:nowrap}.tbl .hw small{display:block;font-size:12px;color:var(--sub)}
.tbl .nm{font-weight:700;line-height:1.45;width:25%}.tbl .nm .nt{display:block;color:var(--r);font-size:12px}
.tbl .tg{margin:0;flex-wrap:nowrap}.tbl .tg i{white-space:nowrap}.tbl .nd{color:var(--sub);font-size:13px}
.tbl tr.r-ng{opacity:.55}.tbl tr.r-ng .nm{text-decoration:line-through}
.tbl .go{min-height:36px;min-width:64px;font-size:15px}.tbl .st{display:inline-block;min-width:0;text-align:right}
''', r'''
DASH=()=>{const l=srt(C.filter(live)),ap=applied().length;
return `<div class="kb"><div><span>応募</span><b class="num">${ap}<small>/${D.cap}</small></b></div><div><span>候補</span><b class="num">${C.length}<small>件</small></b></div>
<div class="rs"><span>規約</span><b>OK<i>${cnt('ok')}</i>未確認<i>${cnt('un')}</i>禁止<i>${cnt('ng')}</i></b></div><div class="bt"><span>Bot</span><b><span class="dot${D.bot.on?' on':''}"></span> ${D.bot.on?'稼働中':'停止中'}</b><span style="font-weight:400">${esc(D.bot.note)}</span></div></div>
<div class="bar"><h3>候補 ${l.length}件・締切が近い順（締切を過ぎたものは除く）</h3>${allGo()}</div>
<table class="tbl"><thead><tr><th>締切</th><th>残り</th><th>候補名</th><th>主催</th><th>応募方法</th><th>自動度</th><th>規約</th><th>要るもの</th><th>アクション</th></tr></thead><tbody>
${l.map(c=>{const d=day(c.dl);return `<tr class="r-${c.rule}"><td class="dt0 num">${md(c.dl)}<small>${wd(c.dl)}</small></td><td><span class="dn${d<=3?' hot':''}">${d===0?'今日':'D-'+d}</span></td><td class="nm">${esc(c.name)}${c.note?`<span class="nt">${esc(c.note)}</span>`:''}</td><td>${esc(c.org)}</td><td class="hw">${esc(c.how).replace(/（(.+)）$/,'<small>$1</small>')}</td>
<td><p class="tg"><i class="lv-${c.lv}">${LV[c.lv]}</i></p></td><td><p class="tg"><i class="ru-${c.rule}">${RULE[c.rule]}</i></p></td><td class="nd">${c.need?esc(c.need):'—'}</td><td>${act(c)}</td></tr>`}).join('')}</tbody></table>`};
'''))

SHARED_JS = r'''
history.replaceState=((r)=>(a,b,u)=>r(a,b,location.pathname+u))(history.replaceState.bind(history));
(()=>{const MQ='(min-width:1024px)';if(!matchMedia(MQ).matches)return;matchMedia(MQ).addEventListener('change',()=>location.reload());
const WD='日月火水木金土',srt=a=>a.slice().sort((a,b)=>a.dl.localeCompare(b.dl)),wd=s=>{const[y,m,d]=s.split('-').map(Number);return WD[new Date(y,m-1,d).getDay()]};
const near=()=>srt(C.filter(c=>c.rule==='ok'&&live(c)&&!isApplied(c)))[0],shown=()=>srt(C.filter(c=>c.rule!=='ng'&&live(c))),cnt=k=>C.filter(c=>c.rule===k).length;
const hero=x=>{const d=x&&day(x.dl);return x?`<section class="cd"><p>応募できる候補で いちばん近い締切</p><div class="big num">${d===0?'今日<small>締切</small>':d+'<small>日</small>'}</div><h2>${esc(x.name)}</h2><p class="s">${esc(x.org)}・${esc(x.how)}・締切 ${md(x.dl)}</p>
${canGo(x)?`<button class="hgo" data-go="${C.indexOf(x)}">GO この候補に申し込む</button>`:going.has(x.name)?'<button class="hgo" disabled>申し込み中…</button>':`<button class="hgo" disabled>素材待ち：${esc(x.need||'')}</button>`}</section>`
 :'<section class="cd"><p>応募できる候補はいまありません</p><h2>規約の確認が済むと、ここに締切がいちばん近い1件が出ます</h2></section>'};
const deco=()=>{const n=$('#nav');if(n.querySelector('.nr'))return;
 n.insertAdjacentHTML('afterbegin','<img class="nlg" src="img/lockup.png" alt="応募さん" width="119" height="34">');
 n.insertAdjacentHTML('beforeend',`<div class="nr"><span class="nd">${TODAY.getMonth()+1}/${TODAY.getDate()} ${WD[TODAY.getDay()]}</span><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></div>`)};
const d0=draw;draw=function(){d0();deco()};
@@JS@@
})();
'''

TPL = r'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<base href="../../app/"><title>案@@N@@ @@T@@ | 応募さん PC表示</title><meta name="theme-color" content="#ffffff"><link rel="icon" href="img/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css"><style>@media (min-width:1024px){@@CSS@@}</style></head><body>
<main id="main"></main><nav id="nav" aria-label="メニュー"></nav><dialog id="about" aria-labelledby="ab-h"></dialog>
<script src="app.js"></script><script>@@SJ@@</script></body></html>'''

def build():
    for n, t, d, nav, css, js in A:
        os.makedirs(f'pc/{n}', exist_ok=True)
        open(f'pc/{n}/index.html', 'w').write(TPL.replace('@@N@@', str(n)).replace('@@T@@', E(t)).replace('@@CSS@@', BASE + nav + css).replace('@@SJ@@', SHARED_JS.replace('@@JS@@', js)))
    cols = [(0, '現行（本番）', 'いまの app/ を1440×900で開いた状態。幅440pxの1列がそのまま中央に載る。比べるための基準。', '../app/')] + [(n, t, d, f'{n}/') for n, t, d, *_ in A]
    B = ''.join(f'''<section{' class="now"' if k == 0 else ''}><div class="cap"><div class="h"><b>{k if k else '今'}</b><h2>{E(t)}</h2></div><p>{E(d)}</p><a class="op" href="{src}" target="_blank" rel="noopener">{'現行を開く' if k == 0 else f'案{k}を単独で開く'} →</a></div>
<a class="shot" href="{src}" target="_blank" rel="noopener"><img src="shots/{k if k else 'now'}.png" alt="{E(t)}（1440×900）" width="1440" height="900" loading="lazy"></a></section>''' for k, t, d, src in cols)
    open('pc/index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>応募さん PC表示の配置 5案 | 見比べボード</title>
<meta property="og:title" content="応募さん PC表示の配置 5案"><meta property="og:description" content="スマホ向けだった応募さんを、PCの広い画面でどう並べるか。カード・リスト＋詳細・規約の列・締切カレンダー・表の5案を1440×900で比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#221916;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1200px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:110px 1fr;gap:24px;align-items:end;padding:28px 0 22px;border-bottom:4px solid #C4021C}}
header>img{{width:110px;display:block}}.tag{{display:inline-block;background:#221916;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:8px 0 12px}}
.say{{margin:0;max-width:860px;font-size:15px}}
section{{padding:36px 0 40px;border-bottom:1px solid #EEE7E1}}
.cap{{display:grid;grid-template-columns:64px minmax(0,1fr) 200px;gap:0 24px;align-items:start;margin-bottom:18px}}
.h{{display:contents}}.h b{{grid-row:1/3;font:900 64px/.9 Archivo;color:#C4021C}}.now .h b{{font:900 30px/1.2 "Noto Sans JP";color:#6E655F}}
h2{{font:900 24px/1.3 "Noto Sans JP";margin:0 0 6px}}.cap p{{margin:0;font-size:14px;grid-column:2}}
.op{{grid-column:3;grid-row:1/3;align-self:start;text-align:center;background:#221916;color:#fff;text-decoration:none;font-weight:700;font-size:14px;padding:12px}}.op:hover{{background:#C4021C}}
.shot{{display:block;border:2px solid #221916}}.shot img{{display:block;width:100%;height:auto}}.now .shot{{border-color:#6E655F}}
.notes{{padding:28px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 6px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:700px){{header{{display:block}}header>img{{width:64px;float:left;margin:0 14px 4px 0}}.say{{clear:both;padding-top:12px}}
.cap{{display:block}}.h{{display:flex;gap:12px;align-items:flex-end;margin-bottom:6px}}.h b{{font-size:48px}}h2{{font-size:20px}}.op{{display:block;margin-top:12px}}}}
</style></head><body><div class="w">
<header><img src="../mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>PC表示の配置 5案</h1>
<p class="say">応募さんは今のままだとスマホ幅の1列がPCの真ん中に載るだけです。PCの広い画面を使う配置を5つ作りました。画像は1440×900の実寸で、本番と同じデータを読んでいます。スマホの見た目は5案とも現行のままです。番号で選んでください。</p></div></header>
{B}
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>PC表示は画面幅1024px以上のときだけです。それより狭い画面は現行のままで、下固定のメニューも残ります。</li><li>色と書体は本番のままです（赤・金・墨、Archivo と Noto Sans JP）。数字と候補はすべて data.json から出しています。</li><li>候補・応募・当選品・設定のタブもPC幅で崩れないように合わせてあります。本番にはまだ入れていません。</li></ul></div>
</div></body></html>''')
    print('ok')

def shot():
    os.makedirs('pc/shots', exist_ok=True)
    def cap(url, out, w, h):
        subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', f'--window-size={w},{h}', '--virtual-time-budget=5000', f'--screenshot={out}', url], capture_output=True)
    B = 'http://localhost:8797/'
    cap(B + 'app/', 'pc/shots/now.png', 1440, 900)
    for n, *_ in A: cap(B + f'pc/{n}/', f'pc/shots/{n}.png', 1440, 900)
    cap(B + 'pc/', '/tmp/og-full.png', 1200, 630)
    from PIL import Image
    Image.open('/tmp/og-full.png').convert('RGB').crop((0, 0, 1200, 630)).save('pc/og.jpg', quality=85)

if __name__ == '__main__':
    build()
    if sys.argv[1:] == ['shot']: shot()
