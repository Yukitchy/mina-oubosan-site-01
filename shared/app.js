// 5案共通：下固定メニュー5タブと、ダッシュボード以外4タブの中身（見た目は各案のCSSが決める）
const I={dash:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
cand:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
apply:'<rect x="3" y="6" width="18" height="13" rx="1"/><path d="M3 7l9 6 9-6"/>',
won:'<path d="M4 10h16v10H4zM3 7h18v3H3zM12 7v13M12 7c-2-4-6-4-6-1s6 1 6 1c0 0 6 2 6-1s-4-3-6 1"/>',
set:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>'};
const ic=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${I[k]}</svg>`;
const TABS=[['dash','ダッシュボード'],['cand','候補'],['apply','応募'],['won','当選品'],['set','設定']];
const n=D.n,md=D.md,R=D.R;
const chip=c=>`<span class="chip r-${c.rule}">${R[c.rule]}</span>`;
const candRow=c=>`<div class="row cand r-${c.rule}"><div class="m"><b>${c.name}</b><small>${c.prize}・${c.how}${c.why?'・<em>'+c.why+'</em>':''}</small></div><div class="dl"><span class="num">${md(c.dl)}</span><small>${c.rule==='ng'?'対象外':'あと'+D.days(c.dl)+'日'}</small></div>${chip(c)}</div>`;
const mini=(rows,lab)=>rows.map(r=>`<div class="row sample"><div class="m"><b>${r[0]}</b><small>${r.slice(1,-1).join('・')}</small></div><span class="chip">${typeof r.at(-1)==='number'?n(r.at(-1))+'円':r.at(-1)}</span><span class="mihon">${lab}</span></div>`).join('');
function cal(){const y=2026,m=11,f=new Date(y,m,1).getDay(),L=31;let c='';for(let i=0;i<f;i++)c+='<i></i>';
 for(let d=1;d<=L;d++)c+=`<i class="${d===D.today.getDate()?'td':''}">${d}</i>`;
 return `<div class="cal"><div class="cw">${'日月火水木金土'.split('').map(w=>`<b>${w}</b>`).join('')}</div><div class="cd">${c}</div></div>`}
const V={
cand:()=>`<h2 class="ttl">候補</h2><p class="lead">候補台帳 ${D.C.length}件・規約 OK ${D.ok.length}／禁止 ${D.ng.length}／未確認 ${D.un.length}</p>
<div class="seg"><button aria-pressed="true">すべて ${D.C.length}</button><button>OK ${D.ok.length}</button><button>未確認 ${D.un.length}</button><button>禁止 ${D.ng.length}</button></div>
<section class="sec"><h3>応募できる（規約OK）</h3>${D.ok.map(candRow).join('')}</section>
<section class="sec"><h3>規約を確認中</h3>${D.un.map(candRow).join('')}</section>
<section class="sec off"><h3>応募対象外（規約で禁止）</h3>${D.ng.map(candRow).join('')}</section>`,
apply:()=>`<h2 class="ttl">応募</h2><p class="lead">応募済み ${D.applied.length}件・上限 ${D.cap}件まで あと${D.cap-D.applied.length}件</p>
<div class="flow"><span>応募済み</span><span>結果待ち</span><span>当選／落選</span></div>
<section class="sec"><h3>応募履歴</h3><p class="empty">まだ応募はありません。最初の応募が済むと、ここに状態つきで並びます。</p>${mini(D.sampleApplied,'見本')}</section>
<section class="sec"><h3>発表日カレンダー 2026年12月</h3>${cal()}<p class="note">発表予定 0件</p></section>
<section class="sec"><h3>当選したときの対応メモ</h3><div class="memo"><p>当選メールが来たら、受け取り方法と期限をここに書き残す。注文や住所の再入力が必要な賞品は、当選品タブにも期限つきで載る。</p></div></section>`,
won:()=>`<h2 class="ttl">当選品</h2><p class="lead">獲得賞品の合計 <b class="num">${n(D.won.reduce((s,w)=>s+w.yen,0))}</b>円・当選 ${D.won.length}件</p>
<section class="sec"><h3>注文期限のある当選品</h3><p class="empty">期限つきの当選品はありません。</p></section>
<section class="sec"><h3>受け取り状況</h3><p class="empty">当選すると、受け取り済み／注文が必要／発送待ち で並びます。</p>${mini(D.sampleWon,'見本')}</section>`,
set:()=>`<h2 class="ttl">設定</h2>
<section class="sec"><h3>応募用プロフィール</h3>${D.profile.map(([k,v])=>`<div class="row kv"><span class="k">${k}</span><span class="m">${v}</span></div>`).join('')}</section>
<section class="sec"><h3>応募ルール</h3><div class="row kv"><span class="k">上限件数</span><span class="m"><b class="num">${D.cap}</b>件（試験運用）</span></div>
${D.cats.map(([k,on])=>`<div class="row"><span class="m">${k}</span><label class="tog"><input type="checkbox" ${on?'checked':''} aria-label="${k}"><i></i></label></div>`).join('')}</section>
<section class="sec"><h3>線引き</h3><div class="line"><div class="do"><b>応募さんがやること</b><ul>${D.doo.map(x=>`<li>${x}</li>`).join('')}</ul></div><div class="dont"><b>やらないこと</b><ul>${D.dont.map(x=>`<li>${x}</li>`).join('')}</ul></div></div></section>`};
function go(t){document.querySelectorAll('#nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.t===t?'page':'false'));
 const m=document.getElementById('main');m.dataset.tab=t;m.innerHTML=t==='dash'?DASH():V[t]();scrollTo(0,0);history.replaceState(0,'','#'+t)}
document.body.insertAdjacentHTML('beforeend',`<nav id="nav">${TABS.map(([k,l])=>`<button data-t="${k}">${ic(k)}<span>${l}</span></button>`).join('')}</nav>`);
document.getElementById('nav').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.t)};
document.addEventListener('click',e=>{const b=e.target.closest('.seg button');if(!b)return;b.parentElement.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 const k=b.textContent.split(' ')[0];document.querySelectorAll('.row.cand').forEach(r=>r.hidden=!(k==='すべて'||r.classList.contains('r-'+{OK:'ok',未確認:'un',禁止:'ng'}[k])));
 document.querySelectorAll('[data-tab=cand] .sec').forEach(s=>s.hidden=![...s.querySelectorAll('.row')].some(r=>!r.hidden))});
go((location.hash.slice(1)in V)?location.hash.slice(1):'dash');
addEventListener('hashchange',()=>{const t=location.hash.slice(1);if(t==='dash'||t in V)go(t)});
