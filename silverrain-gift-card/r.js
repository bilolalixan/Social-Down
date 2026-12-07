const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 567, height: 378}, deviceScaleFactor: 4});
  await p.goto('file://' + process.cwd() + '/card.html');
  await p.waitForTimeout(700);
  await p.pdf({path: 'silverrain-gift-card-150x100.pdf', width: '150mm', height: '100mm', printBackground: true});
  await (await p.$('.card')).screenshot({path: 'silverrain-gift-card-preview.png'});
  const q = await b.newPage();
  await q.goto('file://' + process.cwd() + '/card-print.html');
  await q.waitForTimeout(700);
  await q.pdf({path: 'silverrain-gift-card-PRINT-bleed3mm-cropmarks.pdf', width: '176mm', height: '126mm', printBackground: true});
  await b.close();
})();
