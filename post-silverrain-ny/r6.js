const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1440}, deviceScaleFactor: 2});
  await p.goto('file://' + process.cwd() + '/covers.html');
  await p.waitForTimeout(800);
  const els = await p.$$('.s');
  const n = ['1-left-trio', '2-middle-duo', '3-right-one'];
  for (let i = 0; i < els.length; i++) await els[i].screenshot({path: 'cover-' + n[i] + '.png'});
  await b.close();
})();
