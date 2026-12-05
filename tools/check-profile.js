// 設定タブ 応募用プロフィールの実測。U=公開URLでも可。localStorage だけに保存され、送信が起きないことも見る
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8796/app/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅ ':'❌ ')+m);if(!c)bad++};
for(const [w,h,n] of [[390,844,'sp'],[1280,800,'pc']]){const ctx=await b.newContext({viewport:{width:w,height:n==='pc'?1700:h},deviceScaleFactor:2,permissions:['clipboard-read','clipboard-write']});
 const p=await ctx.newPage(),errs=[],posts=[];p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>{if(r.method()!=='GET')posts.push(r.url())});
 await p.goto(U+'#set');await p.waitForSelector('[data-copy]');await p.evaluate(()=>localStorage.removeItem('oubosan-profile'));await p.reload();await p.waitForSelector('[data-copy]');
 ok(await p.locator('.fr.miss').count()===15,`${n} 空の時 15項目すべてに未入力の目印`);
 ok((await p.textContent('#pf-n'))==='未入力 15/15',`${n} 見出しに 未入力 15/15`);
 ok((await p.textContent('.pv')).includes('localStorage'),`${n} 端末保存の注意書き`);
 await p.waitForTimeout(400);await p.screenshot({path:`shots/app-${n}-set-empty.png`,fullPage:n==='sp'});
 await p.fill('#pf-name','見本 太郎');await p.selectOption('#pf-sex','男性');await p.fill('#pf-birth','1990-05-01');await p.fill('#pf-carrier','au');await p.fill('#pf-msg','いつも楽しみにしています');
 ok((await p.textContent('#pf-age')).trim()==='36歳'&&(await p.textContent('#pf-gen')).trim()==='30代',`${n} 生年月日から年齢・年代が自動で入る`);
 ok(await p.locator('.fr.miss').count()===8,`${n} 入れた7項目の目印が消える（残り8）`);
 await p.reload();await p.waitForSelector('[data-copy]');ok(await p.inputValue('#pf-name')==='見本 太郎'&&await p.inputValue('#pf-sex')==='男性',`${n} 再読み込みしても残る`);
 await p.click('#nav button[data-t=dash]');await p.click('#nav button[data-t=set]');ok(await p.inputValue('#pf-carrier')==='au',`${n} タブを行き来しても残る`);
 await p.click('[data-copy]');await p.waitForTimeout(150);const t=await p.evaluate(()=>navigator.clipboard.readText());
 ok(t.split('\n').length===15&&t.startsWith('氏名：見本 太郎\nふりがな：（未入力）\n性別：男性\n生年月日：1990-05-01\n年齢：36歳\n年代：30代')&&t.includes('携帯会社：au')&&t.includes('応援メッセージ（定型文）：いつも楽しみにしています'),`${n} コピー内容 15行の 項目名：値`);
 ok((await p.textContent('[data-copy]'))==='コピーしました'&&(await p.textContent('#pf-out')).includes('コピーしました')&&await p.inputValue('#pf-msg')==='いつも楽しみにしています',`${n} コピーした旨の表示`);
 await p.screenshot({path:`shots/app-${n}-set-filled.png`,fullPage:n==='sp'});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth);ok(!ov,`${n} 横はみ出しなし`);
 const dj=await p.evaluate(async()=>JSON.stringify(await (await fetch('data.json',{cache:'no-store'})).json()));ok(!dj.includes('見本 太郎'),`${n} data.json に混入なし`);
 ok(!posts.length,`${n} GET以外の通信なし ${posts}`);ok(!errs.length,`${n} JSエラーなし ${errs}`);
 await p.evaluate(()=>localStorage.removeItem('oubosan-profile'));await ctx.close()}
await b.close();console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
