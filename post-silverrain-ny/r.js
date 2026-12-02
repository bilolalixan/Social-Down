const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1350}, deviceScaleFactor: 2});
  await p.goto('file://' + process.cwd() + '/post.html');
  await p.waitForTimeout(800);
  const els = await p.$$('.s');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({path: `silverrain-ny-post-0${i + 1}.png`});
  await b.close();
})();
