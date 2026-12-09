const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const jobs = process.argv.length > 2 ? process.argv.slice(2).map(f => [f, 1286, 1596]) : [['perfil.html', 1227, 1316], ['feed.html', 878, 1581], ['card.html', 1286, 1596]];
  for (const [f, w, h] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.resolve(__dirname, f));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.resolve(__dirname, f.replace('.html', '-depois.png')) });
    await p.close();
  }
  await b.close();
})();
