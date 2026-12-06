// 応募さん かいどき寄せ5案 共通: データ・判定・下固定メニュー・質問・設定。各案は K.start({dash,cand,apply,man}) で画面の描き方を渡す
const K=(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const E=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const TODAY=(d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()))(new Date(Date.now()+(new Date().getTimezoneOffset()+540)*6e4));
const pd=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};
const day=s=>Math.round((pd(s)-TODAY)/864e5);
const WD='日月火水木金土',wd=s=>WD[pd(s).getDay()];
const md=s=>{const d=pd(s);return `${d.getMonth()+1}/${d.getDate()}`};
const RULE={ok:'規約OK',un:'規約未確認',ng:'規約で禁止'},LV={auto:'完全自動',semi:'半自動',off:'対象外'};
let D,C;
const live=c=>day(c.dl)>=0,isApplied=c=>D.applied.some(a=>a.name===c.name)||/^応募済み/.test(c.need||'');
const canGo=c=>c.lv==='auto'&&c.rule==='ok'&&live(c)&&!isApplied(c);
const byDl=(a,b)=>a.dl.localeCompare(b.dl);
const left=s=>{const d=day(s);return d<0?'終了':d===0?'今日まで':`あと${d}日`};
const leftH=s=>`<span class="left${day(s)>=0&&day(s)<=3?' u':''}">${left(s)}</span>`;
// 手で応募する分 = 半自動・フォームURLあり・締切内（本番の手動応募と同じ条件）。済みは端末の localStorage だけ
const MK='kai-manual',mget=()=>JSON.parse(localStorage.getItem(MK)||'{}');
const mDone=c=>!!mget()[c.name]||isApplied(c);
const MAN=()=>{const l=C.filter(c=>c.lv==='semi'&&c.url&&live(c)).sort(byDl);return{todo:l.filter(c=>!mDone(c)),done:l.filter(mDone)}};
const memo=c=>c.need&&!/^応募済み|reCAPTCHA/.test(c.need)?c.need:'';
const ck=(c,t='応募した')=>`<label class="ck"><input type="checkbox" data-man="${C.indexOf(c)}"${mDone(c)?' checked':''}${isApplied(c)?' disabled':''}><span>${t}</span></label>`;
const open=(c,t='フォームを開く')=>`<a class="btn arw" href="${E(c.url)}" target="_blank" rel="noopener">${t}</a>`;
const ruleTag=c=>`<span class="tag${c.rule==='ng'?' r':''}">${RULE[c.rule]}</span>`;
const lvTag=c=>c.lv==='auto'&&c.rule==='ok'?'<span class="tag r box">自動で申込</span>':`<span class="tag">${LV[c.lv]}</span>`;
// 質問
const AK='kai-answers',ans=()=>JSON.parse(localStorage.getItem(AK)||'{}');
const Q=()=>D.questions||[],qDone=(q,a=ans()[q.id])=>!!(q.closed||a&&(a.c||(a.t||'').trim())),qOpen=()=>Q().filter(q=>!qDone(q)).length;
const ico={
dash:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
cand:'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
man:'<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
apply:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 8l9 6 9-6"/>',
q:'<path d="M4 5h16v11H9l-5 4z"/><path d="M10 9a2 2 0 1 1 2.5 1.9c-.4.1-.5.4-.5.8v.3M12 14v.01"/>',
set:'<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>'};
const svg=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const TT={dash:'応募さん',cand:'候補',man:'手動応募',apply:'応募',q:'質問',set:'設定'};
const hd=t=>`<header class="hd"><img src="../../app/img/icon.png" alt=""><h1>${TT[t]}</h1><a class="gear" href="#set"${t==='set'?' aria-current="page"':''} aria-label="設定">${svg(ico.set)}</a></header>`;
const S={f:'all'};let V;
const qV=()=>{const A=ans(),l=Q().slice().sort((a,b)=>qDone(a,A[a.id])-qDone(b,A[b.id]));
 return `<p class="lead">本人にしか答えられないことだけ、Botがここで聞きます。答えはこの端末にだけ残ります。</p>${l.map(q=>{const a=A[q.id]||{};return `<section class="qa${q.closed?' cl':''}"><p class="f">${E(q.for)}・${md(q.at)}${q.closed?'・回答済み':''}</p><h3>${E(q.q)}</h3>
${(q.opts||[]).length?`<div class="opts">${q.opts.map(o=>`<label class="opt"><input type="radio" name="${q.id}" data-q="${q.id}" value="${E(o)}"${a.c===o?' checked':''}${q.closed?' disabled':''}><span>${E(o)}</span></label>`).join('')}</div>`:''}
${q.closed?'':`<textarea data-qt="${q.id}" placeholder="自由欄（あれば）">${E(a.t||'')}</textarea>`}</section>`}).join('')}`};
const setV=()=>`<h2 class="sh">応募に使う情報</h2>${D.profile.map(([k,v])=>`<dl class="kv"><dt>${E(k)}</dt><dd>${E(v)}</dd></dl>`).join('')}
<h2 class="sh">Bot</h2><dl class="kv"><dt>状態</dt><dd><span class="dot ${D.bot.on?'r':''}"></span> ${D.bot.on?'稼働中':'停止中'}</dd></dl><dl class="kv"><dt>メモ</dt><dd>${E(D.bot.note)}</dd></dl>
<dl class="kv"><dt>応募の上限</dt><dd class="num">${D.cap}件</dd></dl><dl class="kv"><dt>データ更新</dt><dd class="num">${md(D.updated)}</dd></dl>`;
function draw(){if(!D)return;const t=(location.hash.slice(1)||'dash');const tab=TT[t]?t:'dash';
 document.body.dataset.tab=tab;
 $('#main').innerHTML=hd(tab)+`<div class="pg">${(tab==='q'?qV:tab==='set'?setV:V[tab])()}</div>`;
 $$('.tabs a').forEach(a=>a.toggleAttribute('aria-current',a.dataset.t===tab));
 const m=MAN().todo.length,q=qOpen();$('.tabs [data-t=man] .bd').textContent=m;$('.tabs [data-t=man] .bd').hidden=!m;$('.tabs [data-t=q] .bd').textContent=q;$('.tabs [data-t=q] .bd').hidden=!q;
 V.after&&V.after(tab)}
function start(v){V=v;
 document.body.insertAdjacentHTML('afterbegin','<main id="main" class="wrap"></main>');
 const tb=(k,l,c='')=>`<a href="#${k}" data-t="${k}"${c}>${svg(ico[k])}<span>${l}</span>${k==='man'||k==='q'?'<i class="bd" hidden></i>':''}</a>`;
 document.body.insertAdjacentHTML('beforeend',`<nav class="tabs" aria-label="メニュー"><div class="in">${tb('dash','ホーム')}${tb('cand','候補')}${tb('man','手動応募',' class="c"')}${tb('apply','応募')}${tb('q','質問')}</div></nav>`);
 addEventListener('hashchange',()=>{draw();scrollTo(0,0)});
 document.addEventListener('click',e=>{const b=e.target.closest('[data-f]');if(b){S.f=b.dataset.f;draw()}});
 document.addEventListener('change',e=>{const d=e.target.dataset;
  if(d.man!=null){const o=mget(),n=C[d.man].name;if(e.target.checked)o[n]=1;else delete o[n];localStorage.setItem(MK,JSON.stringify(o));draw()}
  if(d.q){const A=ans();A[d.q]={...A[d.q],c:e.target.value};localStorage.setItem(AK,JSON.stringify(A));draw()}});
 document.addEventListener('input',e=>{const id=e.target.dataset.qt;if(!id)return;const A=ans();A[id]={...A[id],t:e.target.value};localStorage.setItem(AK,JSON.stringify(A))});
 fetch('../../app/data.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{D=d;C=d.cands;draw()})}
// 候補の絞り込みチップ（全案共通の中身。並べ方は各案）
const FL=[['all','すべて',c=>c.rule!=='ng'],['go','自動で申込',canGo],['semi','手で応募',c=>c.lv==='semi'&&c.rule!=='ng'],['un','規約未確認',c=>c.rule==='un'],['ng','禁止',c=>c.rule==='ng']];
const fl=()=>C.filter(c=>live(c)&&FL.find(f=>f[0]===S.f)[2](c)).sort(byDl);
const chips=()=>`<div class="chips" role="group" aria-label="絞り込み">${FL.map(([k,t,f])=>`<button class="chip" data-f="${k}" aria-pressed="${S.f===k}">${t}<span class="cn">${C.filter(c=>live(c)&&f(c)).length}</span></button>`).join('')}</div>`;
const stat=()=>{const ap=D.applied.length,m=MAN();return{ap,go:C.filter(canGo).length,man:m.todo.length,q:qOpen(),liveN:C.filter(c=>live(c)&&c.rule!=='ng').length}};
return {$,$$,E,day,md,wd,left,leftH,live,isApplied,canGo,byDl,MAN,mDone,memo,ck,open,ruleTag,lvTag,RULE,LV,chips,fl,stat,svg,ico,start,TODAY,get D(){return D},get C(){return C}};
})();
