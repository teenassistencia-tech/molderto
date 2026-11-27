const { chromium, devices } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8080', OUT = process.env.OUT || '/tmp/mt_prints';
require('fs').mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const [nome, opt] of [['pc', { viewport: { width: 1280, height: 860 } }], ['cel', { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }]]) {
    const ctx = await b.newContext(opt);
    if (process.env.LOCALPYO !== '0') await ctx.route('**/config.js*', async r => { const resp = await r.fetch(); let t = await resp.text(); t = t.replace(/PYODIDE_URL: '[^']+'/, "PYODIDE_URL: 'http://localhost:8081/'"); r.fulfill({ response: resp, body: t }); });
    const p = await ctx.newPage();
    for (const pg of (process.argv[2] || '/,/catalogo,/modelo?id=MD-0004,/sob-medida,/precos').split(',')) {
      await p.goto(BASE + pg, { waitUntil: 'networkidle' }).catch(() => {});
      if (pg.startsWith('/modelo')) await p.waitForSelector('#b-svg:not([disabled]), #erro:not([hidden])', { timeout: 120000 }).catch(() => {});
      await p.waitForTimeout(400);
      await p.screenshot({ path: `${OUT}/${nome}_${pg.replace(/[^\w]/g, '_')}.png`, fullPage: process.env.FULL === '1' });
    }
    await ctx.close();
  }
  await b.close(); console.log('ok');
})();
