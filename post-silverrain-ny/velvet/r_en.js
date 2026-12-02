const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1440}, deviceScaleFactor: 2});
  await p.goto('file://' + process.cwd() + '/p-en.html');
  await p.waitForTimeout(1000);
  await p.screenshot({path: 'velvet-middle-en.png'});
  await b.close();
})();
