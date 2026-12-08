const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  for (const n of ['cream-line-beanberry']) {
    const p = await b.newPage({viewport: {width: 397, height: 1123}, deviceScaleFactor: 4});
    await p.goto('file://' + process.cwd() + '/menuA4half-' + n + '.html');
    await p.waitForTimeout(700);
    await p.pdf({path: 'ny-menu-A4half-105x297-' + n + '-105x297.pdf', width: '105mm', height: '297mm', printBackground: true});
    await (await p.$('.card')).screenshot({path: 'ny-menu-A4half-105x297-' + n + '-preview.png'});
    const q = await b.newPage();
    await q.goto('file://' + process.cwd() + '/menuA4half-' + n + '-print.html');
    await q.waitForTimeout(700);
    await q.pdf({path: 'ny-menu-A4half-105x297-' + n + '-PRINT-bleed3mm-cropmarks.pdf', width: '131mm', height: '323mm', printBackground: true});
  }
  await b.close();
})();
