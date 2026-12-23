// Turns each project's page into out/<name>.png at 1280x640, the size GitHub asks for in
// Settings → Social preview.
// Usage: node render.js            (all three)
//        node render.js tyaga      (only the ones named)
const { chromium } = require('playwright');
const path = require('path');

// typeTrain's and ТЯГА's pages are drawings of their own, build.py makes TOP 10 GIER's
const PAGES = { typetrain: 'typetrain.html', tyaga: 'tyaga.html', top10gier: 'out/top10gier.html' };

(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(PAGES);
  const browser = await chromium.launch();
  for (const name of names) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    page.on('pageerror', error => { throw error; }); // stop, rather than save a half-made picture
    await page.goto('file://' + path.join(__dirname, PAGES[name]));
    // tyaga.html sets window.drawn, a promise resolved when its canvas is drawn
    await page.evaluate(() => window.drawn ?? document.fonts.ready);
    await page.screenshot({ path: path.join(__dirname, 'out', name + '.png') });
    console.log('rendered', `out/${name}.png`);
    await page.close();
  }
  await browser.close();
})();
