const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = __dirname;
  const manifest = JSON.parse(fs.readFileSync(path.join(dir, 'manifest.json')));
  const browser = await chromium.launch({ args: ['--no-sandbox', '--force-color-profile=srgb'] });
  const page = await browser.newPage({
    viewport: { width: 1920, height: 1080 },
    deviceScaleFactor: 2,
  });
  fs.mkdirSync(path.join(dir, 'frames'), { recursive: true });
  for (const s of manifest) {
    const url = 'file://' + s.html;
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.waitForTimeout(250); // let inline scripts (microscope dots) settle
    const out = path.join(dir, 'frames', `scene${String(s.no).padStart(2, '0')}.png`);
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
    console.log('shot', s.no);
  }
  await browser.close();
})();
