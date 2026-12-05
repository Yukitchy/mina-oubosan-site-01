// 本番 /app/ の実測。python3 -m http.server 8796 で配信中に node tools/check-app.js（U=公開URLでも可）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8796/app/',T=['dash','cand','apply','won','set'];
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅ ':'❌ ')+m);if(!c)bad++};
for(const vw of [[390,844,'sp'],[1280,800,'pc']]){const p=await b.newPage({viewport:{width:vw[0],height:vw[1]},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U);await p.waitForSelector('#nav button');await p.waitForLoadState('networkidle');
 const N=await p.evaluate(async()=>{const j=await (await fetch('data.json')).json(),t=new Date().toISOString().slice(0,10);const ap=new Set(j.applied.map(a=>a.name));return j.cands.filter(c=>c.lv==='auto'&&c.rule==='ok'&&c.dl>=t&&!ap.has(c.name)).length});
 ok((await p.textContent('.auto .num')).trim()===String(N),`${vw[2]} 自動で申し込めるもの ${N}件表示（data.jsonの完全自動×規約OK×締切内×未応募）`);
 ok(await p.isDisabled('[data-allgo]')===(N===0),`${vw[2]} 全部GOは${N?'押せる':'押せない'}`);
 for(const t of T){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(150);
  ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page',`${vw[2]} ${t} 切替`);
  const g=await p.evaluate(()=>{scrollTo(0,1e6);const nv=document.querySelector('#nav').getBoundingClientRect();
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10));
   const last=[...document.querySelectorAll('#main *')].reduce((m,e)=>Math.max(m,e.getBoundingClientRect().bottom),0);
   return {fix:innerWidth>=1024?nv.top<=0&&getComputedStyle(document.querySelector('#nav')).position==='static':innerHeight-nv.bottom<=24,ov:document.documentElement.scrollWidth>innerWidth,small,hid:innerWidth<1024&&last>nv.top+1}});
  ok(g.fix&&!g.ov&&!g.small.length&&!g.hid,`${vw[2]} ${t} 固定/はみ出し/12px未満/隠れ ${JSON.stringify(g)}`);
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(100);await p.screenshot({path:`shots/app-${vw[2]}-${t}.png`,fullPage:true})}
 await p.click('#nav button[data-t=dash]');await p.click('[data-about]');await p.waitForTimeout(200);
 ok(await p.evaluate(()=>document.querySelector('#about').open),`${vw[2]} ？でポップアップが開く`);await p.screenshot({path:`shots/app-${vw[2]}-about.png`});
 await p.click('[data-close]');ok(!(await p.evaluate(()=>document.querySelector('#about').open)),`${vw[2]} 閉じるで閉じる`);
 await p.click('[data-about]');await p.mouse.click(5,5);ok(!(await p.evaluate(()=>document.querySelector('#about').open)),`${vw[2]} 外側タップで閉じる`);
 ok(!errs.length,`${vw[2]} JSエラーなし ${errs}`);await p.close()}
// GOの動き: data.json を差し替えて完全自動×規約OKを2件作って確かめる（本番データは触らない）
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
await p.route('**/data.json',async r=>{const j=await (await r.fetch()).json();j.cands.forEach(c=>{if(c.lv==='auto')c.lv='semi'});j.cands[2].lv='auto';j.cands[3].lv='auto';j.cands[4].lv='auto';r.fulfill({json:j})});
await p.goto(U);await p.waitForSelector('#nav button');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForSelector('#nav button');
ok(await p.locator('.go').count()===2,'試験: 完全自動×規約OKの2件だけGO（未確認の1件は出ない）');
await p.click('.go >> nth=0');ok(await p.locator('.st.ing').count()>=1,'GO→申し込み中');await p.screenshot({path:'shots/app-go-ing.png'});
await p.waitForTimeout(1400);ok(await p.locator('.st.done').count()>=1,'→応募済み');
await p.click('[data-allgo]');await p.waitForTimeout(1400);ok(await p.locator('.go').count()===0,'全部GOで残りも応募済み');
await p.click('#nav button[data-t=apply]');{const n=await p.evaluate(async()=>(await (await fetch('data.json')).json()).applied.length);ok(await p.locator('[data-tab=apply] .st.done').count()===n,`応募タブ履歴=data.jsonのapplied ${n}件（GOは端末記録でBot待ち）`)};await p.screenshot({path:'shots/app-go-apply.png'});
await p.evaluate(()=>localStorage.clear());
await b.close();console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
