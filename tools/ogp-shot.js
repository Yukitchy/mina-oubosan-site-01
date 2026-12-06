// 応募さんOGP5案用: 本番 /app/ の実画面をSP幅で撮る（ogp/src/*.png）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'https://yukitchy.github.io/mina-oubosan-site-01/app/';
(async()=>{const b=await chromium.launch({channel:'chrome'});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});
await p.goto(U);await p.waitForSelector('#nav button');await p.waitForLoadState('networkidle');await p.waitForTimeout(400);
for(const t of ['dash','cand','apply','won']){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(300);await p.evaluate(()=>scrollTo(0,0));
 await p.screenshot({path:`ogp/src/${t}.png`})}
await b.close()})();
