const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ channel: 'chrome', headless: true });
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 } });
  const p = await ctx.newPage();
  await p.goto('http://localhost:8016/web/login?db=taka');
  await p.fill('input[name=login]', process.env.ODOO_USER);
  await p.fill('input[name=password]', process.env.ODOO_PASS);
  await p.click('button[type=submit]');
  await p.waitForSelector('.o_main_navbar', { timeout: 60000 });
  await ctx.storageState({ path: 'state.json' });
  await p.screenshot({ path: '/tmp/home.png' });
  console.log('logged in', p.url());
  await b.close();
})();
