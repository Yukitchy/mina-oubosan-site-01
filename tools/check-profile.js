// 設定タブ 応募用プロフィールの実測。U=公開URLでも可。保存は localStorage、送信は「送る」を押した時だけ受信口へ（本物の受信口は汚さないようモックで受ける）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8796/app/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅ ':'❌ ')+m);if(!c)bad++};
for(const [w,h,n] of [[390,844,'sp'],[1280,800,'pc']]){const ctx=await b.newContext({viewport:{width:w,height:n==='pc'?1700:h},deviceScaleFactor:2,permissions:['clipboard-read','clipboard-write']});
 const p=await ctx.newPage(),errs=[],posts=[],sent=[];await p.route(u=>u.port==='4340',r=>{sent.push(r.request().postDataJSON());r.fulfill({status:200,contentType:'application/json',headers:{'Access-Control-Allow-Origin':'*'},body:'{"ok":true}'})});p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>{if(r.method()!=='GET'&&!r.url().includes(':4340/'))posts.push(r.url())});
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
 ok(!sent.length,`${n} 押すまで送信しない`);
 await p.click('[data-copy]');await p.waitForTimeout(300);const pr=(sent[0]||{}).profile||{};
 ok(sent.length===1&&Object.keys(pr).length===15&&pr.name==='見本 太郎'&&pr.kana===''&&pr.sex==='男性'&&pr.birth==='1990-05-01'&&pr.age==='36歳'&&pr.gen==='30代'&&pr.carrier==='au'&&pr.msg==='いつも楽しみにしています',`${n} 送信内容 15項目`);
 ok((await p.textContent('[data-copy]'))==='届きました'&&(await p.textContent('#pf-out')).includes('送りました')&&await p.inputValue('#pf-msg')==='いつも楽しみにしています',`${n} 届いた旨の表示`);
 await p.screenshot({path:`shots/app-${n}-set-filled.png`,fullPage:n==='sp'});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth);ok(!ov,`${n} 横はみ出しなし`);
 const dj=await p.evaluate(async()=>JSON.stringify(await (await fetch('data.json',{cache:'no-store'})).json()));ok(!dj.includes('見本 太郎'),`${n} data.json に混入なし`);
 ok(!posts.length,`${n} 受信口以外へ送信なし ${posts}`);ok(!errs.length,`${n} JSエラーなし ${errs}`);
 await p.evaluate(()=>localStorage.removeItem('oubosan-profile'));await ctx.close()}
await b.close();console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
