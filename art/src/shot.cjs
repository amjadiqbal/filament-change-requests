// node shot.cjs <file#variant> out.(png|jpg) width height [t]   (t = transparent background)
const pc = process.env.PLAYWRIGHT_CORE || '/Users/turabi/.npm/_npx/da7caeae9db9c589/node_modules/playwright-core';
const { chromium } = require(pc);
const [, , inp, out, w, h, tr] = process.argv;
(async () => {
  const b = await chromium.launch({ channel: 'chrome', headless: true });
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  const [file, hash] = inp.split('#');
  await p.goto('file://' + require('path').resolve(file) + (hash ? '#' + hash : ''));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => !document.body.dataset.wait || document.body.dataset.ready === '1', null, { timeout: 8000 }).catch(() => {});
  await p.waitForTimeout(250);
  const jpg = out.endsWith('.jpg');
  await p.screenshot({ path: out, omitBackground: !!tr, type: jpg ? 'jpeg' : 'png', ...(jpg ? { quality: 90 } : {}) });
  await b.close();
})();
