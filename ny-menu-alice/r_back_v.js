const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 397, height: 1123}, deviceScaleFactor: 4});
  await p.goto('file://' + process.cwd() + '/back-v.html');
  await p.waitForTimeout(700);
  await p.pdf({path: 'ny-menu-A4half-back-vertical-105x297.pdf', width: '105mm', height: '297mm', printBackground: true});
  await p.screenshot({path: 'ny-menu-A4half-back-vertical-preview.png', clip: {x: 0, y: 0, width: 396.85, height: 1122.5}});
  const q = await b.newPage();
  await q.goto('file://' + process.cwd() + '/back-v-print.html');
  await q.waitForTimeout(700);
  await q.pdf({path: 'ny-menu-A4half-back-vertical-PRINT-bleed3mm-cropmarks.pdf', width: '131mm', height: '323mm', printBackground: true});
  await b.close();
})();
