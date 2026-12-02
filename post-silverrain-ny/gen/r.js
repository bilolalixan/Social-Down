const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1440}, deviceScaleFactor: 2});
  await p.goto('file://' + process.cwd() + '/gen.html');
  await p.waitForTimeout(1200);
  const els = await p.$$('.s');
  const n = ['post1-left-cover', 'post2-middle-cover', 'post3-right-cover', 'slide-the-trio', 'slide-the-duo', 'slide-the-one'];
  for (let i = 0; i < els.length; i++) await els[i].screenshot({path: n[i] + '.png'});
  await b.close();
})();
