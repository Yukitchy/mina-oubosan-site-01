// ogp/card.html#1〜5 → ogp/ogp-1〜5.jpg（1200x630）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
(async()=>{const b=await chromium.launch({channel:'chrome'});const p=await b.newPage({viewport:{width:1200,height:630}});
for(let n=1;n<=5;n++){await p.goto('file://'+__dirname+'/../ogp/card.html#'+n);await p.reload();await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:__dirname+`/../ogp/ogp-${n}.jpg`,type:'jpeg',quality:90})}
await b.close()})();
