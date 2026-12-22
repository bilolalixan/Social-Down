const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 152, height: 208}, deviceScaleFactor: 10});
  await p.goto('file://' + process.cwd() + '/label.html'); await p.waitForTimeout(600);
  await p.pdf({path: 'beanberry-brioche-chicken-40x55.pdf', width: '40mm', height: '55mm', printBackground: true});
  await (await p.$('.lab')).screenshot({path: 'beanberry-brioche-chicken-preview.png'});
  const q = await b.newPage();
  await q.goto('file://' + process.cwd() + '/label-print.html'); await q.waitForTimeout(600);
  await q.pdf({path: 'beanberry-brioche-chicken-PRINT-bleed3mm-cropmarks.pdf', width: '66mm', height: '81mm', printBackground: true});
  await b.close();
})();
