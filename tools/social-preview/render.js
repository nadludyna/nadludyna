// Turns out/<name>.html (made by build.py) into out/<name>.png at 1280x640,
// the size GitHub asks for in Settings → Social preview.
// Usage: node render.js            (all three)
//        node render.js tyaga      (only the ones named)
const { chromium } = require('playwright');
const path = require('path');

const ALL = ['typetrain', 'tyaga', 'top10gier'];

(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : ALL;
  const browser = await chromium.launch();
  for (const name of names) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    await page.goto('file://' + path.join(__dirname, 'out', name + '.html'));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(__dirname, 'out', name + '.png') });
    console.log('rendered', `out/${name}.png`);
    await page.close();
  }
  await browser.close();
})();
