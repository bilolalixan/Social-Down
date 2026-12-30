const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;i<=6;i++){await p.goto('file://'+process.cwd()+'/g'+i+'.html');await p.waitForTimeout(600);await p.screenshot({path:`silverrain-newyear-${i}.png`})}
await b.close()})();
