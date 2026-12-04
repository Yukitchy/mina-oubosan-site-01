# 5案を書き出す。python3 tools/mk.py
import os
R='#C4021C';GD='#D09B1F';INK='#221916'
HEAD='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>応募さん 案{n} {t}</title><link rel="icon" href="../assets/fav32.png"><link rel="apple-touch-icon" href="../assets/fav180.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@300..900&family=Noto+Sans+JP:wght@300;400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/base.css"><style>:root{{--r:'''+R+''';--gd:'''+GD+''';--ink:'''+INK+'''}}
{css}</style></head><body><main id="main"></main>
<script src="../shared/data.js"></script><script>
const LOGO='<img class="logo" src="../assets/lockup.png" alt="応募さん">',ICON='<img class="icon" src="../assets/icon.png" alt="">';
const S={{ap:D.applied.length,wait:D.applied.filter(a=>a.st==='結果待ち').length,win:D.won.length,left:D.cap-D.applied.length,next:D.ok.slice().sort((a,b)=>a.dl-b.dl)[0]}};
const BOT=`<span class="dot"></span>${{D.bot.on?'稼働中':'停止中'}}・前回 ${{D.bot.last}}・次回 ${{D.bot.next}}`;
const WAIT='<p class="empty">結果待ちはまだありません。応募すると、発表日が近い順にここへ並びます。</p>';
function DASH(){{{js}}}
</script><script src="../shared/app.js"></script></body></html>'''
C={}
C[1]=('数字ドーンの管理型','''
:root{--bg:#FBF7F2}#nav{background:#FBF7F2;border-top:2px solid var(--ink)}#nav [aria-current=page]{color:var(--r);box-shadow:inset 0 4px 0 var(--r)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 0 0}.hd time{font:600 13px Archivo}
.hero{padding:24px 0 18px;border-bottom:2px solid var(--ink)}.hero p{margin:0;font-size:13px;font-weight:700}
.hero .big{font-size:76px;font-weight:900;line-height:1;color:var(--r);letter-spacing:-.03em}.hero .big small{font-size:26px;color:var(--ink);margin-left:4px;letter-spacing:0}
.meter{display:grid;grid-template-columns:repeat(25,1fr);gap:3px;margin:14px 0 6px}.meter i{height:10px;background:#E6DED6}.meter i.on{background:var(--r)}
.hero .sub{font-size:13px}.tri{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:2px solid var(--ink)}
.tri div{padding:14px 0 12px;font-size:13px;font-weight:700}.tri div+div{border-left:1px solid var(--ink);padding-left:14px}.tri .num{display:block;font-size:34px;font-weight:900;line-height:1.1}
.bot{display:flex;gap:8px;align-items:center;font-size:13px;padding:12px 0;border-bottom:1px solid var(--ink)}.dot{width:8px;height:8px;border-radius:50%;background:#2E8B57;flex:none}
.row.cand{border-bottom:1px solid #E2D8CF}''','''return `<div class="hd">${LOGO}<time>${md(D.today)} 金</time></div>
<section class="hero"><p>応募済み（試験運用の上限 ${D.cap}件）</p><div class="big num">${S.ap}<small>/ ${D.cap}件</small></div>
<div class="meter">${Array.from({length:D.cap},(_,i)=>`<i class="${i<S.ap?'on':''}"></i>`).join('')}</div><p class="sub">上限まで あと${S.left}件</p></section>
<div class="tri"><div>結果待ち<span class="num">${S.wait}</span></div><div>当選<span class="num">${S.win}</span></div><div>候補<span class="num">${D.C.length}</span></div></div>
<div class="bot">${BOT}</div>
<section class="sec"><h3>結果待ち（発表が近い順）</h3>${WAIT}</section>
<section class="sec"><h3>締切が近い新規候補</h3>${D.soon.slice(0,5).map(candRow).join('')}</section>`''')
C[2]=('締切カウントダウン主役型','''
:root{--bg:#fff}#nav{background:var(--ink);color:#fff}#nav button{opacity:.6}#nav [aria-current=page]{opacity:1;color:#fff;box-shadow:inset 0 -3px 0 var(--r)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 0 12px}.hd small{font-size:12px;font-weight:700}
.cd{background:var(--r);color:#fff;padding:20px 20px 18px;margin:0 -18px}.cd p{margin:0;font-size:13px;font-weight:700}
.cd .big{font-size:96px;font-weight:900;line-height:.95;letter-spacing:-.04em}.cd .big small{font-size:28px;margin-left:6px;letter-spacing:0}
.cd h2{font-size:20px;font-weight:900;margin:10px 0 2px}.cd .s{font-size:13px}.cd button{margin-top:14px;width:100%;border:0;background:#fff;color:var(--r);font-weight:900;font-size:15px;padding:13px}
.dl{display:flex;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #EEE7E1}.dl .d{width:60px;flex:none;text-align:center;border:2px solid var(--ink);font:900 18px/1.1 Archivo;padding:6px 0}
.dl .d small{display:block;font:700 12px "Noto Sans JP"}.dl.hot .d{background:var(--ink);color:#fff}.dl .m{flex:1;min-width:0}.dl .m b{display:block}.dl .m small{font-size:12px;opacity:.75}
.stat{display:flex;justify-content:space-between;font-size:13px;padding:12px 0;border-top:2px solid var(--ink);margin-top:26px}.stat b{font:900 20px Archivo}
.bot{display:flex;gap:8px;align-items:center;font-size:13px;padding:10px 0}.dot{width:8px;height:8px;border-radius:50%;background:#2E8B57}''','''const x=S.next,d=D.days(x.dl);
return `<div class="hd">${LOGO}<small>${md(D.today)} 金</small></div>
<section class="cd"><p>応募できる候補で いちばん近い締切</p><div class="big num">${d}<small>日</small></div><h2>${x.name}</h2><p class="s">${x.prize}・${x.how}・締切 ${md(x.dl)}</p><button>この候補に応募する</button></section>
<section class="sec"><h3>締切が近い順（禁止は除く）</h3>${D.soon.slice(0,6).map(c=>`<div class="dl${D.days(c.dl)<=7?' hot':''}"><div class="d">D-${D.days(c.dl)}<small>${md(c.dl)}</small></div><div class="m"><b>${c.name}</b><small>${c.prize}・${c.how}</small></div>${chip(c)}</div>`).join('')}</section>
<section class="sec"><h3>結果待ち（発表が近い順）</h3>${WAIT}</section>
<div class="stat"><span>応募 <b>${S.ap}</b>/${D.cap}</span><span>結果待ち <b>${S.wait}</b></span><span>当選 <b>${S.win}</b></span></div><div class="bot">${BOT}</div>`''')
C[3]=('当選を祝うゲーム型','''
:root{--bg:#FFF6E3}#nav{background:#fff;border-top:3px solid var(--ink)}#nav [aria-current=page]{color:var(--r)}#nav [aria-current=page] svg{fill:var(--gd)}
.band{background:var(--r);color:#fff;margin:0 -18px;padding:16px 18px 20px;display:grid;grid-template-columns:1fr 112px;align-items:end;gap:8px}
.band .logo{height:30px;background:#fff;padding:5px 8px;border-radius:6px;box-sizing:content-box}.band p{margin:12px 0 0;font-size:13px;font-weight:700}.band .big{font-size:44px;font-weight:900;line-height:1}.band .big small{font-size:16px;margin-left:4px}
.band .icon{width:112px;display:block;background:#fff;border-radius:50%;padding:8px}
.card{background:#fff;border:3px solid var(--ink);border-radius:14px;padding:14px;margin-top:18px;box-shadow:4px 4px 0 var(--ink)}.card h3{font-size:14px;font-weight:900;margin-bottom:8px}
.stamps{display:grid;grid-template-columns:repeat(10,1fr);gap:5px}.stamps i{aspect-ratio:1;border-radius:50%;border:2px dashed #C9BCA9}.stamps i.on{background:var(--r);border:0}.stamps i:nth-child(10n){border-color:var(--gd);border-style:solid}
.card .s{font-size:13px;margin:8px 0 0}.shelf{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.shelf div{border:2px dashed var(--gd);border-radius:10px;text-align:center;padding:10px 4px;font-size:12px;font-weight:700;color:#8A6A10}
.shelf b{display:block;font:900 26px Archivo;color:var(--gd)}.hunt{display:flex;gap:10px;overflow-x:auto;margin:0 -18px;padding:4px 18px 8px}
.hunt>div{flex:0 0 190px;background:#fff;border:3px solid var(--ink);border-radius:14px;padding:12px}.hunt b{display:block;font-size:14px;line-height:1.4;margin:6px 0 4px}.hunt small{font-size:12px;display:block}.hunt .num{font-weight:900;font-size:22px;color:var(--r)}
.bot{display:flex;gap:8px;align-items:center;font-size:13px;font-weight:700;margin-top:18px}.dot{width:10px;height:10px;border-radius:50%;background:#2E8B57}''','''return `<section class="band"><div>${LOGO}<p>獲得した賞品</p><div class="big num">${n(D.won.reduce((s,w)=>s+w.yen,0))}<small>円</small></div></div>${ICON}</section>
<div class="bot">${BOT}</div>
<section class="card"><h3>応募スタンプ ${S.ap}/${D.cap}</h3><div class="stamps">${Array.from({length:D.cap},(_,i)=>`<i class="${i<S.ap?'on':''}"></i>`).join('')}</div><p class="s">1通出すごとに 赤いスタンプが1つ押されます</p></section>
<section class="card"><h3>当選の棚</h3><div class="shelf"><div><b>${S.win}</b>当選</div><div><b>${S.wait}</b>結果待ち</div><div><b>${S.left}</b>残りの応募</div></div><p class="s">結果待ちは発表日が近い順にここへ並びます。</p></section>
<section class="sec"><h3>締切が近い 次のねらい</h3><div class="hunt">${D.soon.slice(0,5).map(c=>`<div>${chip(c)}<b>${c.name}</b><small>${c.prize}</small><span class="num">あと${D.days(c.dl)}日</span></div>`).join('')}</div></section>`''')
C[4]=('台帳リスト型','''
:root{--bg:#fff}#nav{background:#fff;border-top:1px solid var(--ink)}#nav [aria-current=page]{color:#fff;background:var(--ink)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:3px double var(--ink)}.hd time{font:600 13px Archivo}
.led{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;border-bottom:1px solid var(--ink)}.led div{padding:10px 0 8px 10px;font-size:12px;font-weight:700}.led div:first-child{padding-left:0}.led div+div{border-left:1px solid #D8D0C9}
.led .num{display:block;font-size:26px;font-weight:800;line-height:1.2}.led .num small{font-size:13px;opacity:.6}.led .rd .num{color:var(--r)}
.bar{display:flex;height:12px;margin:12px 0 6px}.bar i{display:block}.leg{display:flex;gap:14px;font-size:12px;font-weight:700}.leg i{display:inline-block;width:10px;height:10px;margin-right:4px;vertical-align:-1px}
table{width:100%;border-collapse:collapse;font-size:13px}th{text-align:left;font-size:12px;font-weight:700;opacity:.65;border-bottom:1px solid var(--ink);padding:6px 4px}td{padding:9px 4px;border-bottom:1px solid #E7E0DA;vertical-align:top}
td.n{font:700 14px Archivo;white-space:nowrap}td b{display:block;font-size:14px}td small{font-size:12px;opacity:.7}tr.r-ng td{opacity:.5}
.bot{display:flex;gap:8px;align-items:center;font:500 13px Archivo,"Noto Sans JP";padding:10px 0;border-bottom:1px solid var(--ink)}.dot{width:8px;height:8px;background:#2E8B57;border-radius:50%}''','''const T=D.C.length,bar=[['ok',D.ok.length,'var(--ink)'],['un',D.un.length,'#BDB3AA'],['ng',D.ng.length,'var(--r)']];
return `<div class="hd">${LOGO}<time>${md(D.today)} 金</time></div>
<div class="led"><div class="rd">応募済み<span class="num">${S.ap}<small>/${D.cap}</small></span></div><div>結果待ち<span class="num">${S.wait}</span></div><div>当選<span class="num">${S.win}</span></div><div>候補<span class="num">${T}</span></div></div>
<div class="bot">${BOT}</div>
<section class="sec"><h3>候補台帳の規約チェック</h3><div class="bar">${bar.map(([k,v,c])=>`<i style="flex:${v};background:${c}"></i>`).join('')}</div>
<div class="leg">${bar.map(([k,v,c])=>`<span><i style="background:${c}"></i>${R[k]} ${v}</span>`).join('')}</div></section>
<section class="sec"><h3>結果待ち（発表が近い順）</h3><table><tr><th>発表</th><th>懸賞</th><th>状態</th></tr><tr><td colspan="3"><small>まだ0件</small></td></tr></table></section>
<section class="sec"><h3>締切が近い新規候補</h3><table><tr><th>締切</th><th>懸賞</th><th>規約</th></tr>${D.soon.slice(0,7).map(c=>`<tr class="r-${c.rule}"><td class="n">${md(c.dl)}</td><td><b>${c.name}</b><small>${c.prize}・${c.how}</small></td><td>${chip(c)}</td></tr>`).join('')}</table></section>`''')
C[5]=('ミニマル型','''
:root{--bg:#fff}#nav{background:rgba(255,255,255,.96);border-top:1px solid #E4DDD7}#nav button{color:#9A918A}#nav [aria-current=page]{color:var(--ink)}#nav [aria-current=page] span{border-bottom:2px solid var(--r)}
.hd{padding:20px 0 0}.hd .logo{height:26px}.hero{padding:44px 0 30px;border-bottom:1px solid #E4DDD7}.hero p{margin:0;font-size:13px;color:#7A716B}
.hero .big{font-size:88px;font-weight:300;line-height:1;letter-spacing:-.04em}.hero .big small{font-size:22px;color:#9A918A;margin-left:6px;letter-spacing:0}
.kv2{display:flex;justify-content:space-between;padding:14px 0;border-bottom:1px solid #E4DDD7;font-size:14px}.kv2 .num{font-weight:400;font-size:18px}
.r5{display:flex;gap:14px;padding:13px 0;border-bottom:1px solid #F0EBE7;font-size:14px;align-items:baseline}.r5 .num{width:44px;flex:none;color:#7A716B}.r5 .m{flex:1;min-width:0}.r5 small{display:block;font-size:12px;color:#9A918A}.r5 .d{font:400 13px Archivo;flex:none}.r5 .d.hot{color:var(--r)}
.bot{font-size:12px;color:#7A716B;display:flex;gap:8px;align-items:center;padding:14px 0}.dot{width:6px;height:6px;border-radius:50%;background:var(--ink)}
.sec h3{font-weight:500;color:#7A716B}''','''return `<div class="hd">${LOGO}</div>
<section class="hero"><p>応募済み</p><div class="big num">${S.ap}<small>/ ${D.cap}</small></div></section>
<div class="kv2"><span>結果待ち</span><span class="num">${S.wait}</span></div><div class="kv2"><span>当選</span><span class="num">${S.win}</span></div><div class="kv2"><span>候補（規約OK）</span><span class="num">${D.C.length}（${D.ok.length}）</span></div>
<section class="sec"><h3>結果待ち</h3><p class="empty">まだありません</p></section>
<section class="sec"><h3>締切が近い候補</h3>${D.soon.slice(0,5).map(c=>`<div class="r5"><span class="num">${md(c.dl)}</span><div class="m">${c.name}<small>${c.prize}・規約 ${R[c.rule]}</small></div><span class="d${D.days(c.dl)<=7?' hot':''}">${D.days(c.dl)}日</span></div>`).join('')}</section>
<div class="bot">${BOT}</div>`''')
for k,(t,css,js) in C.items():
    os.makedirs(str(k),exist_ok=True);open(f'{k}/index.html','w').write(HEAD.format(n=k,t=t,css=css,js=js))
print('ok')
