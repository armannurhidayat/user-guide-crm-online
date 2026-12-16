// Usage: node shot.js jobs.json   (jobs: [{file, url, wait?, clicks?:[selector], fullPage?, clip?:selector, delay?}])
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const OUT = path.resolve(__dirname, '../images');
const HIDE = `.o_neutralize_banner, #oe_neutralize_banner, div:has(> .o_neutralize_banner){display:none!important}
  body > div[style*="background-color: #D9534F"]{display:none!important}
  .o_tooltip, .o_tooltip_overlay{display:none!important}`;
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch({ channel: 'chrome', headless: true });
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, storageState: path.join(__dirname, 'state.json'), deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  for (const j of jobs) {
    try {
      await p.setViewportSize({ width: 1600, height: j.h || 900 });
      if (j.raw) { await p.goto('http://localhost:8016' + j.raw, { waitUntil: 'load' }); }
      if (j.url) await p.goto('about:blank');
      if (j.url) await p.goto('http://localhost:8016/web' + j.url, { waitUntil: 'load' }); if (j.url) await p.waitForSelector('.o_main_navbar', { timeout: 60000 });
      await p.addStyleTag({ content: HIDE }).catch(()=>{});
      await p.evaluate(() => { const b = document.getElementById('oe_neutralize_banner'); if (b) b.parentElement.style.display = 'none'; });
      if (j.wait) await p.waitForSelector(j.wait, { timeout: 30000 });
      if (j.search) { await p.waitForTimeout(1000); await p.fill('.o_searchview_input', j.search); await p.waitForTimeout(800); if (j.searchField) await p.click(`.o_searchview_autocomplete li:has-text('Search ${j.searchField} for')`); else await p.keyboard.press('Enter'); await p.waitForTimeout(1500); }
      if (j.clicks) await p.waitForTimeout(1500);
      for (const c of (j.clicks || [])) { await p.click(c, { timeout: 15000 }); await p.waitForTimeout(500); }
      if (j.js) await p.evaluate(j.js);
      if (j.scroll) { await p.locator(j.scroll).first().scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, 0)); }
      await p.waitForTimeout(j.delay || 1200);
      const file = path.join(OUT, j.file); fs.mkdirSync(path.dirname(file), { recursive: true });
      if (j.clip) await (await p.$(j.clip)).screenshot({ path: file });
      else if (j.crop) await p.screenshot({ path: file, clip: { x: 0, y: j.crop[0], width: 1600, height: j.crop[1] } });
      else await p.screenshot({ path: file, fullPage: !!j.fullPage });
      console.log('OK', j.file);
    } catch (e) { console.log('FAIL', j.file, e.message.split('\n')[0]); }
  }
  await b.close();
})();
