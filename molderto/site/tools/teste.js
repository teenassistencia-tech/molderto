// teste do site com Playwright: abre modelos, espera a faca, baixa SVG/PDF
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.BASE || 'http://localhost:8080';
const LOCALPYO = process.env.LOCALPYO !== '0';
const OUT = process.env.OUT || '/tmp/mt_teste';
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1280, height: 900 } });
  if (LOCALPYO) await ctx.route('**/config.js*', async r => {
    const resp = await r.fetch(); let t = await resp.text();
    t = t.replace(/PYODIDE_URL: '[^']+'/, "PYODIDE_URL: 'http://localhost:8081/'");
    r.fulfill({ response: resp, body: t });
  });
  await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  const p = await ctx.newPage();
  const erros = [];
  p.on('pageerror', e => erros.push('pageerror ' + e.message));
  p.on('console', m => { if (m.type() === 'error') erros.push('console ' + m.text()); });
  const alvos = (process.argv[2] || 'id=MD-0001').split(',');
  for (const a of alvos) {
    const t0 = Date.now();
    await p.goto(BASE + (a.startsWith('/') ? a : '/modelo?' + a));
    await p.waitForSelector('#b-svg:not([disabled]), #erro:not([hidden])', { timeout: 180000 });
    const err = await p.$eval('#erro', e => e.hidden ? '' : e.textContent);
    if (err) { console.log(a, 'ERRO', err); continue; }
    const [d1] = await Promise.all([p.waitForEvent('download'), p.click('#b-svg')]);
    await d1.saveAs(OUT + '/' + d1.suggestedFilename());
    const [d2] = await Promise.all([p.waitForEvent('download'), p.click('#b-pdf')]);
    await d2.saveAs(OUT + '/' + d2.suggestedFilename());
    console.log(a, 'ok', ((Date.now() - t0) / 1000).toFixed(1) + 's', d1.suggestedFilename(), d2.suggestedFilename());
    if (process.env.SHOT) await p.screenshot({ path: OUT + '/shot_' + a.replace(/[^\w-]/g, '_') + '.png' });
  }
  console.log('erros:', erros.slice(0, 10));
  await b.close();
})();
