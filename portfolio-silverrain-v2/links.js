const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('https://www.silverrain.asia/',{waitUntil:'networkidle',timeout:60000}).catch(e=>console.log(e.message));
await p.waitForTimeout(2000);
console.log(await p.title());
const l=await p.evaluate(()=>[...new Set([...document.querySelectorAll('a')].map(a=>a.href))]);
console.log(l.join('\n'));
console.log((await p.evaluate(()=>document.body.innerText)).slice(0,3000));
await b.close()})();
