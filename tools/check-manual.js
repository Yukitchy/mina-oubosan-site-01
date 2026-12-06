// 手動応募タブ5案の実測と撮影。repo ルートで python3 -m http.server 8798 → node tools/check-manual.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const fs=require('fs');
const B=process.env.U||'http://localhost:8798/manual/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅ ':'❌ ')+m);if(!c)bad++};
fs.mkdirSync('manual/shots',{recursive:true});
for(const n of [1,2,3,4,5])for(const vw of [[390,844,'sp'],[1440,900,'pc']]){
 const p=await b.newPage({viewport:{width:vw[0],height:vw[1]},deviceScaleFactor:vw[2]==='sp'?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(B+n+'/');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForSelector('main[data-tab=man]');await p.waitForLoadState('networkidle');
 const k=`案${n} ${vw[2]}`;
 ok(await p.getAttribute('#nav button[data-t=man]','aria-current')==='page',`${k} 手動応募タブで開く`);
 ok((await p.textContent('#main')).includes('JAしまね'),`${k} JAしまねが載る`);
 const g=await p.evaluate(()=>{const small=[...document.querySelectorAll('#main *,#nav *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10));
  const navOv=[...document.querySelectorAll('#nav button')].some(b=>b.scrollWidth>b.clientWidth+1);
  return {ov:document.documentElement.scrollWidth>innerWidth,small,navOv}});
 ok(!g.ov&&!g.small.length&&!g.navOv,`${k} はみ出し/12px未満/メニュー溢れ ${JSON.stringify(g)}`);
 // 1件目を応募した→下へ沈む
 const [fi,first]=await p.evaluate(()=>{const i=document.querySelector('[data-man]:not(:checked)');return [i.dataset.man,C[i.dataset.man].name]});
 await p.locator(`[data-man="${fi}"]`).click({force:true});await p.waitForTimeout(150);
 const pos=await p.evaluate(nm=>{const t=document.querySelector('#main').textContent;return t.lastIndexOf(nm)>t.length*0.5},first);
 ok(pos,`${k} 「${first}」を応募した→下半分へ沈む`);
 await p.reload();await p.waitForSelector('main[data-tab=man]');
 ok(await p.evaluate(nm=>[...document.querySelectorAll('[data-man]:checked')].some(i=>C[i.dataset.man].name===nm),first),`${k} 再読み込み後もチェックが残る`);
 await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForSelector('main[data-tab=man]');await p.waitForTimeout(300);
 if(vw[2]==='sp')await p.addStyleTag({content:'#nav{position:static!important}'});
 await p.screenshot({path:`manual/shots/${n}-${vw[2]}.png`,fullPage:vw[2]==='sp'});
 ok(!errs.length,`${k} JSエラーなし ${errs}`);await p.close()}
const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto(B);await p.waitForTimeout(800);await p.screenshot({path:'manual/og.jpg',type:'jpeg',quality:85});
await b.close();console.log(bad?`❌ ${bad}件NG`:'全部✅')})();
