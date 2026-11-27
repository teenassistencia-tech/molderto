// teste local da vitrine: node teste_vitrine.js <saida> [pagina1,pagina2...]  (site em :8080, pyodide local em :8081, three do node_modules)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const OUT = process.argv[2] || 'shots'; fs.mkdirSync(OUT, { recursive: true });
const BASE = process.env.BASE || 'http://localhost:8080';
const THREE = path.join(__dirname, 'node_modules', 'three');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const erros = [];
  async function ctxNovo(vw, mob) {
    const ctx = await b.newContext({ viewport: vw, deviceScaleFactor: 1, isMobile: !!mob, hasTouch: !!mob });
    await ctx.route('**/config.js*', async r => { const resp = await r.fetch(); let t = await resp.text(); t = t.replace(/PYODIDE_URL: '[^']+'/, "PYODIDE_URL: 'http://localhost:8081/'"); r.fulfill({ response: resp, body: t }); });
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await ctx.route(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)/, r => {
      const rel = new URL(r.request().url()).pathname.replace(/^\/npm\/three@0\.160\.0\//, '');
      r.fulfill({ path: path.join(THREE, rel), contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } });
    });
    return ctx;
  }
  const pags = (process.argv[3] || '/,/catalogo,/faca/md-0024,/estrutura/e0040').split(',');
  for (const [nome, vw, mob] of [['pc', { width: 1280, height: 860 }, 0], ['cel', { width: 390, height: 844 }, 1]]) {
    const ctx = await ctxNovo(vw, mob); const p = await ctx.newPage();
    p.on('pageerror', e => erros.push(nome + ' pageerror ' + e.message)); p.on('console', m => { if (m.type() === 'error') erros.push(nome + ' console ' + m.text().slice(0, 200)); });
    for (const u of pags) {
      const t0 = Date.now();
      await p.goto(BASE + u, { waitUntil: 'load' });
      let info = '';
      if (/\/(faca|estrutura|modelo|dieline|troquel|structure|estructura|model)/.test(u)) {
        try { await p.waitForSelector('#c3d:not([hidden])', { timeout: 120000 }); await p.waitForTimeout(1500); info = '3D ok ' + ((Date.now() - t0) / 1000).toFixed(1) + 's'; }
        catch (e) { info = '3D NAO APARECEU ' + (await p.$eval('#erro', e => e.hidden ? '' : e.textContent).catch(() => '')); }
        await p.screenshot({ path: `${OUT}/${nome}_${u.replace(/[^\w-]/g, '_')}.png` });
      } else {
        await p.waitForTimeout(1200);
        await p.screenshot({ path: `${OUT}/${nome}_${u.replace(/[^\w-]/g, '_') || 'home'}.png`, fullPage: !!process.env.FULL });
      }
      const lado = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      console.log(nome, u, info, lado ? 'ROLAGEM LATERAL' : '');
    }
    await ctx.close();
  }
  console.log('erros:', erros.slice(0, 15));
  await b.close();
})();
