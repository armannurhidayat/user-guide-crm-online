// Usage: node pdf.js in.html out.pdf   (HTML from md2pdf.py)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome', headless: true });
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(src), { waitUntil: 'load' });
  // Very wide screenshots get their own landscape page so the numbers stay readable.
  await p.evaluate(() => document.querySelectorAll('figure img').forEach(i => { if (i.naturalWidth > 1700) i.closest('figure').classList.add('wide'); }));
  await p.pdf({
    path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:8px;color:#888;width:100%;padding:0 14mm;display:flex;justify-content:space-between"><span class="title"></span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
  });
  await b.close();
  console.log('PDF', out);
})();
