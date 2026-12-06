// 応募さん 本番（案2 締切カウントダウン主役型）。中身は data.json だけ差し替える
const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const I={dash:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
cand:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
apply:'<rect x="3" y="6" width="18" height="13" rx="1"/><path d="M3 7l9 6 9-6"/>',
won:'<path d="M4 10h16v10H4zM3 7h18v3H3zM12 7v13M12 7c-2-4-6-4-6-1s6 1 6 1c0 0 6 2 6-1s-4-3-6 1"/>',
q:'<path d="M4 5h16v11H9l-5 4z"/><path d="M10 9a2 2 0 1 1 2.5 1.9c-.4.1-.5.4-.5.8v.3M12 14v.01"/>',
set:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>'};
const TABS=[['dash','ダッシュボード'],['cand','候補'],['apply','応募'],['won','当選品'],['q','質問'],['set','設定']];
const RULE={ok:'規約OK',un:'規約未確認',ng:'規約で禁止'},LV={auto:'完全自動',semi:'半自動',off:'対象外'};
const jst=()=>new Date(new Date().toLocaleString('en-US',{timeZone:'Asia/Tokyo'}));
const TODAY=(d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()))(jst());
const day=s=>{const [y,m,d]=s.split('-').map(Number);return Math.round((new Date(y,m-1,d)-TODAY)/864e5)};
const md=s=>s.slice(5).replace('-','/').replace(/^0/,'').replace('/0','/');
let D,C,tab='dash';const going=new Set();
// 応募済みは data.json の applied だけが正。端末の localStorage はGOを押した記録（Bot待ち）
const KEY='oubosan-applied',saved=()=>JSON.parse(localStorage.getItem(KEY)||'[]');
const applied=()=>D.applied,goed=c=>saved().some(a=>a.name===c.name),isApplied=c=>applied().some(a=>a.name===c.name);
const canGo=c=>c.lv==='auto'&&c.rule==='ok'&&day(c.dl)>=0&&!isApplied(c)&&!goed(c)&&!going.has(c.name);
const live=c=>day(c.dl)>=0;
const dtag=c=>{const d=day(c.dl);return `<div class="d${d<=3?' hot':''}">${d<0?'済':d===0?'今日':'D-'+d}<small>${md(c.dl)}</small></div>`};
function act(c){const i=C.indexOf(c);
 if(isApplied(c))return '<span class="st done">応募済み</span>';
 if(going.has(c.name))return '<span class="st ing">申し込み中</span>';
 if(goed(c))return '<span class="st ing">GO済み・Bot待ち</span>';
 if(canGo(c))return `<button class="go" data-go="${i}">GO</button>`;
 if(c.rule==='ng')return '<span class="st off">対象外</span>';
 if(c.rule==='un')return '<span class="st">規約確認中</span>';
 return '<span class="st">素材待ち</span>'}
const row=c=>`<div class="dl r-${c.rule} l-${c.lv}">${dtag(c)}<div class="m"><b>${esc(c.name)}</b><small>${esc(c.org)}・${esc(c.how)}</small>
<p class="tg"><i class="lv-${c.lv}">${LV[c.lv]}</i><i class="ru-${c.rule}">${RULE[c.rule]}</i>${c.need&&c.lv==='semi'?`<span>要るもの：${esc(c.need)}</span>`:''}${c.note?`<em>${esc(c.note)}</em>`:''}</p></div>${act(c)}</div>`;
const goList=()=>C.filter(canGo);
const allGo=()=>{const n=goList().length;return `<div class="auto"><div><p>自動で申し込めるもの</p><b class="num">${n}</b><span>件</span></div><button class="allgo" data-allgo ${n?'':'disabled'}>全部GO${n?'（'+n+'件）':''}</button>
<small>GOが出るのは「完全自動」かつ「規約OK」の候補だけ。${n?'':'いまは0件：規約OKの3件はレシート等が要る半自動で、ほかは規約を確認中です。'}</small></div>`};
function DASH(){const ok=C.filter(c=>c.rule==='ok'&&live(c)&&!isApplied(c)).sort((a,b)=>a.dl.localeCompare(b.dl)),x=ok[0];
 const ap=applied().length,list=C.filter(c=>c.rule!=='ng'&&live(c)).sort((a,b)=>a.dl.localeCompare(b.dl));
 const cnt=k=>C.filter(c=>c.rule===k).length,d=x&&day(x.dl);
 const hero=x?`<section class="cd"><p>応募できる候補で いちばん近い締切</p><div class="big num">${d===0?'今日<small>締切</small>':d+'<small>日</small>'}</div><h2>${esc(x.name)}</h2><p class="s">${esc(x.org)}・${esc(x.how)}・締切 ${md(x.dl)}</p>
 ${canGo(x)?`<button class="hgo" data-go="${C.indexOf(x)}">GO この候補に申し込む</button>`:going.has(x.name)?'<button class="hgo" disabled>申し込み中…</button>':`<button class="hgo" disabled>素材待ち：${esc(x.need||'')}</button>`}</section>`
 :'<section class="cd"><p>応募できる候補はいまありません</p><h2>規約の確認が済むと、ここに締切がいちばん近い1件が出ます</h2></section>';
 return `<header class="hd"><img class="logo" src="img/lockup.png" alt="応募さん" width="119" height="34"><small>${TODAY.getMonth()+1}/${TODAY.getDate()} ${'日月火水木金土'[TODAY.getDay()]}</small><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></header>
${hero}${allGo()}
<section class="sec"><h3>締切が近い順（規約で禁止のものは除く）</h3>${list.map(row).join('')}</section>
<div class="stat"><span>応募 <b>${ap}</b>/${D.cap}</span><span>候補 <b>${C.length}</b></span><span>OK ${cnt('ok')}・禁止 ${cnt('ng')}・未確認 ${cnt('un')}</span></div>
<div class="bot"><span class="dot${D.bot.on?' on':''}"></span>Bot ${D.bot.on?'稼働中':'停止中'}・${esc(D.bot.note)}</div>`}
const SEC=[['go','GO対象（完全自動・規約OK）',c=>c.lv==='auto'&&c.rule==='ok','いまは0件です。Botが登録プロフィールだけで申し込みまで完結できる候補が見つかると、ここに並びます。'],
 ['semi','素材待ち（半自動・規約OK）',c=>c.lv==='semi'&&c.rule==='ok'],['un','規約を確認中（確認が済むまでGOは出ません）',c=>c.rule==='un'],['ng','対象外（規約で自動応募が禁止）',c=>c.rule==='ng']];
// 設定タブの応募用プロフィール。個人情報なので端末の localStorage と Mac の受信口（~/oubosan-inbox）だけに置く（data.json・公開リポジトリ混入は禁止）
const PK='oubosan-profile',pf=()=>JSON.parse(localStorage.getItem(PK)||'{}');
const PF=[['name','氏名','autocomplete="name"'],['kana','ふりがな'],['sex','性別','sel:男性,女性,回答しない'],['birth','生年月日','type="date" autocomplete="bday"'],['age','年齢','auto'],['gen','年代','auto'],
 ['zip','郵便番号','inputmode="numeric" autocomplete="postal-code" placeholder="123-4567"'],['addr','住所','autocomplete="street-address"'],['tel','電話番号','type="tel" autocomplete="tel"'],['mail','メールアドレス','type="email" autocomplete="email"'],
 ['job','職業','list="pf-job"'],['work','屋号・勤務先'],['carrier','携帯会社','list="pf-car"'],['msg','応援メッセージ（定型文）','area'],['memo','自由メモ','area']];
const ageOf=b=>{if(!b)return '';const [y,m,d]=b.split('-').map(Number);let a=TODAY.getFullYear()-y;if(TODAY.getMonth()+1<m||(TODAY.getMonth()+1===m&&TODAY.getDate()<d))a--;return a>=0&&a<130?a:''};
const pfVal=(k,o=pf())=>{const a=ageOf(o.birth);return k==='age'?(a===''?'':a+'歳'):k==='gen'?(a===''?'':Math.floor(a/10)*10+'代'):(o[k]||'').trim()};
function pfRow([k,l,a='']){const v=esc(pf()[k]||''),id='pf-'+k;
 const f=a==='auto'?`<output id="${id}" class="ao">${esc(pfVal(k))||'生年月日から自動で入ります'}</output>`
 :a==='area'?`<textarea id="${id}" data-pf="${k}" rows="3">${v}</textarea>`
 :a.startsWith('sel:')?`<select id="${id}" data-pf="${k}"><option value="">選んでください</option>${a.slice(4).split(',').map(o=>`<option${o===pf()[k]?' selected':''}>${o}</option>`).join('')}</select>`
 :`<input id="${id}" data-pf="${k}" value="${v}" ${a}>`;
 return `<div class="row kv fr${pfVal(k)?'':' miss'}" data-row="${k}"><label class="k" for="${id}">${l}</label><div class="m">${f}</div></div>`}
const pfLists='<datalist id="pf-job"><option>会社員<option>自営業<option>経営者・役員<option>公務員<option>パート・アルバイト<option>学生<option>専業主婦・主夫<option>無職<option>その他</datalist><datalist id="pf-car"><option>docomo<option>au<option>SoftBank<option>楽天モバイル<option>ahamo<option>povo<option>LINEMO<option>UQ mobile<option>Y!mobile<option>その他</datalist>';
function pfMark(){const o=pf();let n=0;PF.forEach(([k])=>{const v=pfVal(k,o),r=document.querySelector(`[data-row=${k}]`);if(!v)n++;if(!r)return;r.classList.toggle('miss',!v);const out=r.querySelector('output');if(out)out.textContent=v||'生年月日から自動で入ります'});
 const e=$('#pf-n');if(e)e.textContent=n?`未入力 ${n}/${PF.length}`:'すべて入力済み'}
const pfText=()=>{const o=pf();return PF.map(([k,l])=>`${l}：${pfVal(k,o)||'（未入力）'}`).join('\n')};
const clip=async t=>{try{await navigator.clipboard.writeText(t)}catch{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}};
// 受信口: ユウキのMac（Tailscale圏内だけ届く）。届いた回答は ~/oubosan-inbox/ に保存され、応募ランが拾う
const INBOX='https://yuukimacbook.taila43dd0.ts.net:4340';
async function send(path,body,b,m,label,ok){b.disabled=true;b.textContent='送信中…';
 try{const r=await fetch(INBOX+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw new Error(r.status);
  b.textContent='届きました';b.classList.add('ok');m.textContent=ok}
 catch(e){await clip(body.text||pfText());b.textContent=label;m.textContent='Macに届きませんでした（Tailscale がオフか Mac が寝ています）。代わりに内容をコピーしたので、チャットに貼って渡してください。'}
 b.disabled=false;clearTimeout(send.t);send.t=setTimeout(()=>{b.textContent=label;b.classList.remove('ok')},2500)}
function pfCopy(){const o=pf(),p={};PF.forEach(([k])=>p[k]=pfVal(k,o));
 send('/profile',{profile:p},$('[data-copy]'),$('#pf-out'),'プロフィールを送る',`${PF.length}項目を応募さんに送りました（未入力 ${PF.filter(([k])=>!p[k]).length}件）。次の応募から使われます。`)}
document.addEventListener('input',e=>{const k=e.target.dataset&&e.target.dataset.pf;if(!k)return;const o=pf();o[k]=e.target.value;localStorage.setItem(PK,JSON.stringify(o));pfMark()});
// 質問タブ。質問は data.json の questions（運用ジョブが追記）、回答は端末の localStorage＋送信ボタンで Mac の受信口へ（公開ファイルへ書かない）
const AK='oubosan-answers',ans=()=>JSON.parse(localStorage.getItem(AK)||'{}');
const Q=()=>D.questions||[],qDone=(q,a=ans()[q.id])=>!!(q.closed||a&&(a.c||(a.t||'').trim())),qOpen=()=>Q().filter(q=>!qDone(q)).length;
function qBadge(){const b=$('#nav [data-t=q] .bd'),n=qOpen();if(b){b.textContent=n;b.hidden=!n}
 const e=$('#q-n');if(e)e.textContent=n?`未回答 ${n}件`:'すべて回答済み'}
function qCard(q){const a=ans()[q.id]||{},d=qDone(q),id=esc(q.id);
 return `<div class="qa${d?' done':''}" data-qid="${id}"><p class="qm"><span class="qs">${q.closed?'受け取り済み':d?'回答済み':'未回答'}</span>${q.for?esc(q.for)+'・':''}${md(q.at||'')}</p><b class="qq">${esc(q.q)}</b>
${(q.opts||[]).length?`<div class="qo" role="radiogroup">${q.opts.map(o=>`<label><input type="radio" name="q-${id}" value="${esc(o)}" data-qa="${id}"${a.c===o?' checked':''}><span>${esc(o)}</span></label>`).join('')}</div>`:''}
<textarea data-qt="${id}" rows="2" aria-label="自由入力" placeholder="${(q.opts||[]).length?'補足があれば（任意）':'ここに回答を書く'}">${esc(a.t||'')}</textarea></div>`}
const qText=()=>{const A=ans(),r=Q().filter(q=>qDone(q,A[q.id])&&!q.closed);
 return '【応募さん 質問への回答】\n'+r.map(q=>{const a=A[q.id];return `■${q.id} ${q.q}\n→ ${[a.c,(a.t||'').trim()].filter(Boolean).join('／')}`}).join('\n\n')};
function qCopy(){const A=ans(),r=Q().filter(q=>qDone(q,A[q.id])&&!q.closed),m=$('#q-out');
 if(!r.length){m.textContent='まだ回答がありません。答えてから送ってください。';return}
 const a={};r.forEach(q=>a[q.id]={...A[q.id],q:q.q,for:q.for||''});
 send('/answers',{answers:a,text:qText()},$('[data-qcopy]'),m,'回答を送る',`${r.length}件の回答を応募さんに送りました。次の応募ランで反映されます。`)}
function qSave(id,k,v){const A=ans(),a=A[id]||{};a[k]=v;a.at=new Date().toISOString();A[id]=a;localStorage.setItem(AK,JSON.stringify(A));
 const q=Q().find(x=>x.id===id),c=document.querySelector(`[data-qid="${CSS.escape(id)}"]`);
 if(c){const d=qDone(q);c.classList.toggle('done',d);c.querySelector('.qs').textContent=q.closed?'受け取り済み':d?'回答済み':'未回答'}qBadge()}
document.addEventListener('change',e=>{const id=e.target.dataset&&e.target.dataset.qa;if(id)qSave(id,'c',e.target.value)});
document.addEventListener('input',e=>{const id=e.target.dataset&&e.target.dataset.qt;if(id)qSave(id,'t',e.target.value)});
const V={
cand:()=>{const n=k=>C.filter(SEC.find(s=>s[0]===k)[2]).length;
 return `<h2 class="ttl">候補</h2><p class="lead">候補 ${C.length}件・規約 OK ${C.filter(c=>c.rule==='ok').length}／禁止 ${C.filter(c=>c.rule==='ng').length}／未確認 ${C.filter(c=>c.rule==='un').length}</p>${allGo()}
<div class="seg"><button aria-pressed="true" data-k="all">すべて ${C.length}</button>${SEC.map(s=>`<button aria-pressed="false" data-k="${s[0]}">${s[1].split('（')[0]} ${n(s[0])}</button>`).join('')}</div>
${SEC.map(([k,h,f,e])=>{const r=C.filter(f).sort((a,b)=>a.dl.localeCompare(b.dl));return `<section class="sec${k==='ng'?' off':''}" data-k="${k}"><h3>${h}</h3>${r.length?r.map(row).join(''):`<p class="empty">${e}</p>`}</section>`}).join('')}`},
apply:()=>{const a=applied();return `<h2 class="ttl">応募</h2><p class="lead">応募済み ${a.length}件・試験運用の上限 ${D.cap}件まで あと${D.cap-a.length}件</p>
<div class="flow"><span>GO</span><span>申し込み中</span><span>応募済み</span><span>結果待ち</span></div>
<section class="sec"><h3>応募履歴（新しい順）</h3>${a.length?a.slice().reverse().map(x=>`<div class="dl"><div class="d">${md(x.at)}<small>応募</small></div><div class="m"><b>${esc(x.name)}</b><small>${esc(x.org||'')}・締切 ${md(x.dl)}</small></div><span class="st done">応募済み</span></div>`).join(''):'<p class="empty">まだ応募はありません。候補でGOを押すと、ここに状態つきで並びます。</p>'}</section>`},
won:()=>`<h2 class="ttl">当選品</h2><p class="lead">当選 ${D.won.length}件</p>
<section class="sec"><h3>注文期限のある当選品</h3><p class="empty">期限つきの当選品はありません。</p></section>
<section class="sec"><h3>受け取り状況</h3><p class="empty">当選すると、受け取り済み／注文が必要／発送待ち で並びます。</p></section>`,
q:()=>{const A=ans(),l=Q().slice().sort((a,b)=>qDone(a,A[a.id])-qDone(b,A[b.id])||(b.at||'').localeCompare(a.at||''));
 return `<h2 class="ttl">質問</h2><p class="lead">申し込みの途中で出た、本人にしか答えられない質問です。<b id="q-n"></b></p>
<p class="pv">回答は<b>この端末のブラウザ（localStorage）だけ</b>に保存します。答え終わったら下のボタンを押すと、応募さんに自動で届きます。</p>
<section class="sec">${l.length?l.map(qCard).join(''):'<p class="empty">いまは質問はありません。</p>'}</section>
<button class="cp" data-qcopy>回答を送る</button><p class="note" id="q-out" aria-live="polite">回答済みの質問だけを、ユウキのMacにある応募さんの受信口へ送ります（Tailscale がオンの端末から）。</p>`},
set:()=>`<h2 class="ttl">設定</h2>
<section class="sec pf"><h3>応募用プロフィール <span class="pc" id="pf-n"></span></h3>
<p class="pv">ここに入れた内容は<b>この端末のブラウザ（localStorage）だけ</b>に保存します。「プロフィールを送る」を押した時だけ、ユウキのMacにある受信口へ届きます（公開リポジトリや data.json には書きません）。</p>
${PF.map(pfRow).join('')}
<button class="cp" data-copy>プロフィールを送る</button><p class="note" id="pf-out" aria-live="polite">押すと応募さんに届き、次の応募から使われます（Tailscale がオンの端末から）。</p></section>
<section class="sec"><h3>応募ルール</h3><div class="row kv"><span class="k">上限件数</span><span class="m"><b class="num">${D.cap}</b>件（試験運用）</span></div>
<div class="row kv"><span class="k">自動で申し込む</span><span class="m">完全自動 かつ 規約OK の候補だけ</span></div>
<div class="row kv"><span class="k">規約が未確認</span><span class="m">確認が済むまで申し込まない</span></div></section>
<section class="sec"><h3>線引き</h3><div class="line"><div class="do"><b>応募さんがやること</b><ul><li>懸賞の候補を集めて規約を読む</li><li>完全自動で申し込めるものはGOで申し込む</li><li>結果待ちと当選品の期限を見張る</li></ul></div>
<div class="dont"><b>やらないこと</b><ul><li>規約で自動応募が禁止されているものへの応募</li><li>上限${D.cap}件を超える応募</li><li>レシートやコードの代わりになるものの作成</li></ul></div></div></section>`};
function draw(){const m=$('#main');m.dataset.tab=tab;m.innerHTML=tab==='dash'?DASH():V[tab]();if(tab==='set'){m.insertAdjacentHTML('beforeend',pfLists);pfMark()}qBadge()}
function go(t){tab=t;document.querySelectorAll('#nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.t===t?'page':'false'));draw();scrollTo(0,0);history.replaceState(0,'','#'+t)}
function apply1(c){if(!canGo(c))return;going.add(c.name);draw();
 setTimeout(()=>{going.delete(c.name);localStorage.setItem(KEY,JSON.stringify([...saved(),{name:c.name,org:c.org,dl:c.dl,at:`${TODAY.getFullYear()}-${String(TODAY.getMonth()+1).padStart(2,'0')}-${String(TODAY.getDate()).padStart(2,'0')}`,st:'Bot待ち'}]));draw()},1200)}
function about(){const d=$('#about');
 d.innerHTML=`<div class="in"><div class="top"><img src="img/icon.png" alt=""><h2 id="ab-h">応募さんについて</h2></div>
<p>懸賞の申し込みを代わりにこなす係です。</p><ul><li>懸賞の候補を集めて、規約を読んで応募してよいかを判定する</li><li>登録プロフィールだけで申し込めるものは、GOで申し込む</li><li>結果待ちと当選品の受け取り期限を見張る</li></ul>
<h3>線引き</h3><div class="rule">規約で自動応募が禁止されているものには、絶対に応募しません。<br>試験運用の上限は${D.cap}件です。</div>
<button class="close" data-close>閉じる</button></div>`;d.showModal()}
const reload=()=>{document.body.classList.add('rl');Promise.all(['./','app.js','app.css','data.json'].map(u=>fetch(u,{cache:'reload'}).catch(()=>0))).finally(()=>location.replace(location.pathname+'?r='+Date.now()+location.hash))}; // キャッシュを取り直してから読み込み直す
document.addEventListener('click',e=>{const g=k=>e.target.closest('['+k+']');let b;
 if(g('data-reload'))return reload();
 if(g('data-copy'))return pfCopy();
 if(g('data-qcopy'))return qCopy();
 if(g('data-about'))return about();
 if(g('data-close')||e.target===$('#about'))return $('#about').close();
 if(b=g('data-go'))return apply1(C[b.dataset.go]);
 if(g('data-allgo'))return goList().forEach(apply1);
 if((b=e.target.closest('#nav button')))return go(b.dataset.t);
 if((b=e.target.closest('.seg button'))){b.parentElement.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
  document.querySelectorAll('[data-tab=cand] .sec').forEach(s=>s.hidden=!(b.dataset.k==='all'||s.dataset.k===b.dataset.k))}});
addEventListener('hashchange',()=>{const t=location.hash.slice(1);if(t!==tab&&(t==='dash'||t in V))go(t)});
fetch('data.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{D=d;C=d.cands;
 $('#nav').innerHTML=TABS.map(([k,l])=>`<button data-t="${k}"><svg viewBox="0 0 24 24" aria-hidden="true">${I[k]}</svg><span>${l}</span>${k==='q'?'<i class="bd" hidden></i>':''}</button>`).join('');
 go(location.hash.slice(1)in V?location.hash.slice(1):'dash')});
