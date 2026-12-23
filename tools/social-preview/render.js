// Turns each project's page into out/<name>.png at 1280x640, the size GitHub asks for in
// Settings → Social preview.
// Usage: node render.js            (all three)
//        node render.js typetrain  (only the ones named)
const { chromium } = require('playwright');
const path = require('path');

// typeTrain's page is drawn by hand, build.py makes the other two
const PAGES = { typetrain: 'typetrain.html', tyaga: 'out/tyaga.html', top10gier: 'out/top10gier.html' };

(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(PAGES);
  const browser = await chromium.launch();
  for (const name of names) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    await page.goto('file://' + path.join(__dirname, PAGES[name]));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(__dirname, 'out', name + '.png') });
    console.log('rendered', `out/${name}.png`);
    await page.close();
  }
  await browser.close();
})();
