// かいどき寄せ5案の実測と撮影。repo ルートで python3 -m http.server 8799 → node tools/check-kai.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const fs=require('fs');
const B=process.env.U||'http://localhost:8799/kai/';const T=['dash','cand','man','apply','q','set'];
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{if(!c){console.log('❌ '+m);bad++}};
for(const n of [1,2,3,4,5])for(const [w,h,k] of [[390,844,'sp'],[1440,900,'pc']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:k==='sp'?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(B+n+'/');await p.evaluate(()=>localStorage.clear());
 for(const t of T){await p.goto(B+n+'/#'+t);await p.reload();await p.waitForSelector('.pg');await p.waitForTimeout(400);
  const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth,small:[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,8)),len:document.querySelector('.pg').textContent.length}));
  ok(!g.ov&&!g.small.length&&g.len>20,`案${n} ${k} ${t} ${JSON.stringify(g)}`);
  if(k==='sp'||['dash','cand','man'].includes(t))await p.screenshot({path:`kai/shots/${n}-${k}-${t}.png`,fullPage:false});}
 ok(!errs.length,`案${n} ${k} JSエラー ${errs}`);await p.close()}
await b.close();console.log(bad?`❌ ${bad}件NG`:'全部✅')})();
