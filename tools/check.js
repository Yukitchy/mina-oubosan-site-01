// 5案×5タブを実ブラウザで押して確かめ、スマホ幅で撮る。node tools/check.js（:8796で配信中に）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8796/',T=['dash','cand','apply',"won",'set'];
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{if(!c){console.log('❌ '+m);bad++}};
for(const n of [1,2,3,4,5]){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U+n+'/');await p.waitForLoadState('networkidle');
 for(const [i,t] of T.entries()){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(150);
  ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page',`案${n} ${t} 現在タブ表示`);
  const g=await p.evaluate(()=>{const nv=document.querySelector('#nav').getBoundingClientRect();scrollTo(0,1e6);const nv2=document.querySelector('#nav').getBoundingClientRect();
   const lb=[...document.querySelectorAll('#nav span')].map(s=>s.scrollWidth>s.parentElement.clientWidth);
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10));
   const last=[...document.querySelectorAll('#main *')].reduce((m,e)=>Math.max(m,e.getBoundingClientRect().bottom),0);
   return {fix:Math.abs(nv.bottom-nv2.bottom)<1&&innerHeight-nv2.bottom<=24,cut:lb.some(x=>x),ov:document.documentElement.scrollWidth>innerWidth,small,hid:last>nv2.top+1}});
  ok(g.fix,`案${n} ${t} メニューが下に固定`);ok(!g.cut,`案${n} ${t} タブ名が欠けない`);ok(!g.ov,`案${n} ${t} 横はみ出し`);ok(!g.small.length,`案${n} ${t} 12px未満 ${g.small}`);ok(!g.hid,`案${n} ${t} 最後の行がメニューに隠れる`);
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(100);await p.screenshot({path:`shots/${n}-${t}.png`});
  if(t==='dash')await p.screenshot({path:`shots/${n}-full.png`,fullPage:true})}
 ok(!errs.length,`案${n} JSエラー ${errs}`);await p.close()}
await b.close();console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
