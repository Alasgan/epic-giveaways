const { chromium } = require('/data/.hermes/work/pwtest/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({
    executablePath: '/data/.hermes/work/pw-browsers/chromium_headless_shell-1259/chrome-headless-shell-linux64/chrome-headless-shell',
    args: ['--no-sandbox', '--disable-dev-shm-usage']
  });
  const errors = [];
  const page = await browser.newPage({ viewport: { width: 1280, height: 950 } });
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text().slice(0, 200)); });
  await page.goto('file:///data/.hermes/work/epic-history/index.html', { waitUntil: 'load' });
  await page.waitForTimeout(600);
  console.log('title:', await page.title());
  console.log('rows:', await page.$$eval('.row', els => els.length));
  console.log('count text:', await page.$eval('#count', el => el.textContent));
  await page.screenshot({ path: '/data/.hermes/work/epic-history/preview-desktop.png' });

  // поиск
  await page.fill('#q', 'селест');
  await page.waitForTimeout(200);
  await page.fill('#q', 'celeste');
  await page.waitForTimeout(300);
  console.log('search celeste:', await page.$eval('#count', el => el.textContent));
  await page.screenshot({ path: '/data/.hermes/work/epic-history/preview-search.png' });
  await page.fill('#q', '');

  const m = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await m.goto('file:///data/.hermes/work/epic-history/index.html', { waitUntil: 'load' });
  await m.waitForTimeout(500);
  await m.screenshot({ path: '/data/.hermes/work/epic-history/preview-mobile.png' });

  console.log('errors:', errors.slice(0, 5));
  await browser.close();
})();
