const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  for (const n of ['burgundy', 'ivory', 'white', 'black', 'cream-black', 'burgundy-line', 'cream-line', 'cream-line-beanberry']) {
    const p = await b.newPage({viewport: {width: 375, height: 794}, deviceScaleFactor: 4});
    await p.goto('file://' + process.cwd() + '/menu3-' + n + '.html');
    await p.waitForTimeout(700);
    await p.pdf({path: 'ny-menu-v3-' + n + '-99x210.pdf', width: '99mm', height: '210mm', printBackground: true});
    await (await p.$('.card')).screenshot({path: 'ny-menu-v3-' + n + '-preview.png'});
    const q = await b.newPage();
    await q.goto('file://' + process.cwd() + '/menu3-' + n + '-print.html');
    await q.waitForTimeout(700);
    await q.pdf({path: 'ny-menu-v3-' + n + '-PRINT-bleed3mm-cropmarks.pdf', width: '125mm', height: '236mm', printBackground: true});
  }
  await b.close();
})();
