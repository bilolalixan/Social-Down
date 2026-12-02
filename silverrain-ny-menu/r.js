const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 794, height: 1123}, deviceScaleFactor: 3});
  await p.goto('file://' + process.cwd() + '/menu.html');
  await p.waitForTimeout(600);
  await p.screenshot({path: 'silverrain-ny-packages.png', clip: {x: 0, y: 0, width: 794, height: 1123}});
  await p.pdf({path: 'silverrain-ny-packages.pdf', width: '210mm', height: '297mm', printBackground: true});
  await b.close();
})();
