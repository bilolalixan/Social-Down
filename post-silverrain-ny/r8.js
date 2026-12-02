const {chromium} = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const jobs = [
    ['covers2.html', ['post1-trio-slide1-cover', 'post2-duo-slide1-cover', 'post3-one-slide1-cover']],
    ['vF.html', ['post1-trio-slide2', 'post2-duo-slide2', 'post3-one-slide2']],
  ];
  for (const [file, names] of jobs) {
    const p = await b.newPage({viewport: {width: 1080, height: 1440}, deviceScaleFactor: 2});
    await p.goto('file://' + process.cwd() + '/' + file);
    await p.waitForTimeout(1000);
    const els = await p.$$('.s');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({path: 'final/' + names[i] + '.png'});
    await p.close();
  }
  await b.close();
})();
