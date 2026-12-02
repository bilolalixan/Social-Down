const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  for (const v of ['A', 'B', 'C']) {
    const p = await b.newPage({viewport: {width: 1080, height: 1440}, deviceScaleFactor: 2});
    await p.goto('file://' + process.cwd() + `/v${v}.html`);
    await p.waitForTimeout(800);
    const els = await p.$$('.s');
    const names = ['trio', 'duo', 'one'];
    for (let i = 0; i < els.length; i++) await els[i].screenshot({path: `pin-${v}-${i + 1}-${names[i]}.png`});
    await p.close();
  }
  await b.close();
})();
