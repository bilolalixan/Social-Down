const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 567, height: 378}, deviceScaleFactor: 4});
  await p.goto('file://' + process.cwd() + '/card-inter-white.html');
  await p.waitForTimeout(700);
  await p.pdf({path: 'silverrain-gift-card-INTER-WHITE-150x100.pdf', width: '150mm', height: '100mm', printBackground: true});
  await (await p.$('.card')).screenshot({path: 'silverrain-gift-card-INTER-WHITE-preview.png'});
  const q = await b.newPage();
  await q.goto('file://' + process.cwd() + '/card-inter-white-print.html');
  await q.waitForTimeout(700);
  await q.pdf({path: 'silverrain-gift-card-INTER-WHITE-PRINT-bleed3mm-cropmarks.pdf', width: '176mm', height: '126mm', printBackground: true});
  await b.close();
})();
