const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(let i=1;i<=6;i++){await p.goto('file://'+process.cwd()+'/b'+i+'.html');await p.waitForTimeout(500);await p.screenshot({path:`silverrain-bali-ny-howto-${i}.png`})}
await b.close()})();
