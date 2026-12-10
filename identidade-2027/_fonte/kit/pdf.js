const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.resolve(__dirname, 'canva.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.pdf({ path: path.resolve(__dirname, 'santo-achado-antes-e-depois.pdf'), width: '1920px', height: '1080px', printBackground: true });
  const n = await p.evaluate(() => document.querySelectorAll('.pg').length);
  for (let i = 0; i < n; i++) { await p.evaluate(i => window.scrollTo(0, i * 1080), i); await p.screenshot({ path: path.resolve(__dirname, `cv-${i + 1}.png`), clip: { x: 0, y: i * 1080, width: 1920, height: 1080 }, fullPage: true }); }
  await b.close();
})();
