const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:1440,height:900},deviceScaleFactor:2});const p=await ctx.newPage();
const pages=[['home',''],['about','about'],['services','services'],['packages','packages'],['booking','booking'],['contact','contact'],['blog','blog'],['post','blog/spa-gift-certificate-ideas'],['faq','faq'],['sacura','services/ritual-sacura'],['kz','for-kazakhstan']];
const out={};
for(const [n,u] of pages){
 await p.goto('https://silverrain.asia/'+u,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});
 await p.waitForTimeout(1500);
 await p.evaluate(async()=>{let y=0;const H=document.body.scrollHeight;while(y<H){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,300));y+=innerHeight*.5}await new Promise(r=>setTimeout(r,2000));window.scrollTo(0,0)});
 await p.addStyleTag({content:'[class*=fixed],[style*="position: fixed"]{display:none!important}header{position:absolute!important}'});
 await p.waitForTimeout(1000);
 const secs=await p.evaluate(()=>[...document.querySelectorAll('section, footer')].filter(s=>s.offsetHeight>250&&!s.parentElement.closest('section')).map(s=>({y:Math.round(s.getBoundingClientRect().top+scrollY),h:s.offsetHeight,t:(s.innerText||'').slice(0,70).replace(/\n/g,' | ')})));
 out[n]=secs;
 await p.screenshot({path:`${n}-clean.png`,fullPage:true});
 console.log(n,await p.evaluate(()=>document.body.scrollHeight));secs.forEach((s,i)=>console.log(' ',i,s.y,s.h,s.t));
}
require('fs').writeFileSync('secs.json',JSON.stringify(out));
const m=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});const q=await m.newPage();
for(const [n,u] of [['home',''],['services','services'],['booking','booking'],['packages','packages'],['sacura','services/ritual-sacura']]){
 await q.goto('https://silverrain.asia/'+u,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});await q.waitForTimeout(2500);
 await q.screenshot({path:`m-${n}.png`});}
await b.close()})();
