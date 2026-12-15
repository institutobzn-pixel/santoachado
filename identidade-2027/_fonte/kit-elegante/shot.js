const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const a of process.argv.slice(2)) {
    const [f, w, h] = a.split(':');
    const p = await b.newPage({ viewport: { width: +w, height: +h } });
    await p.goto('file://' + path.resolve(__dirname, f));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(250);
    await p.screenshot({ path: path.resolve(__dirname, f.replace('.html', '.png')), omitBackground: true });
    await p.close();
  }
  await b.close();
})();
