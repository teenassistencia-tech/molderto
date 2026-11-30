const { chromium } = require('playwright'); const fs = require('fs');
const S = process.argv[2], OUT = S + '/prints'; fs.mkdirSync(OUT, { recursive: true });
const g1 = fs.readFileSync(S + '/g1.json', 'utf8'), g0 = fs.readFileSync(S + '/g0.json', 'utf8');
const FAKE = `const G1=${g1};const G0=${g0};
onmessage=e=>{const m=e.data; if(m.tipo==='iniciar'){setTimeout(()=>postMessage({tipo:'pronto'}),50);return;}
 if(m.tipo==='gerar'){const g=JSON.parse(JSON.stringify(m.marca!==false?G1:G0)); const pdf=m.marca!==false?null:Uint8Array.from(atob(g.pdf),c=>c.charCodeAt(0));
 setTimeout(()=>postMessage({tipo:'faca',id:m.id,svg:g.svg,pdf,legenda:g.legenda,montagem:g.montagem,nome:g.nome,t:g.t,material:g.material,p3d:g.p3d,v3d:g.v3d}),80);}};`;
const PAGES = { pt: '/faca/md-0040-caixa-para-brinquedo-p-com-visor-retangular', en: '/en/dieline/md-0040-toy-box-s-with-rectangular-window', es: '/es/troquel/md-0040-caja-para-juguete-p-con-ventana-rectangular' };
(async () => {
  const b = await chromium.launch(); let falhas = [];
  for (const ass of [false, true]) for (const [lg, url] of Object.entries(PAGES)) for (const w of [390, 1280]) {
    if (ass && w === 390 && lg !== 'pt') continue;
    const ctx = await b.newContext({ viewport: { width: w, height: 860 }, acceptDownloads: true });
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await ctx.route(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)/, r => { const p = r.request().url().replace(/.*three@0\.160\.0\//, ''); r.fulfill({ path: S + '/nm/node_modules/three/' + p, contentType: 'text/javascript' }); });
    await ctx.route('**/assets/worker.js*', r => r.fulfill({ body: FAKE, contentType: 'text/javascript' }));
    await ctx.route('**/api/conta*', r => r.fulfill({ body: JSON.stringify({ ok: true, ate: '30/12/2026', ateMs: Date.now() + 864e6, plano: 'mensal' }), contentType: 'application/json' }));
    if (ass) await ctx.addInitScript(() => localStorage.setItem('mt_pag', JSON.stringify({ tk: 'teste', ateMs: Date.now() + 864e6 })));
    await ctx.addInitScript(() => { window.__blobs = []; const o = URL.createObjectURL; URL.createObjectURL = x => { window.__blobs.push(x && x.type); return o(x); }; });
    const pg = await ctx.newPage(); const erros = [];
    pg.on('pageerror', e => erros.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/fonts|Failed to load resource/.test(m.text())) erros.push(m.text()); });
    await pg.goto('http://localhost:8090' + url); await pg.waitForTimeout(2500);
    const tag = `${ass ? 'ass' : 'free'}_${lg}_${w}`;
    await pg.screenshot({ path: `${OUT}/${tag}_3d.png` });
    await pg.click('#v-faca'); await pg.waitForTimeout(600);
    await pg.screenshot({ path: `${OUT}/${tag}_faca.png` });
    const r = await pg.evaluate(() => ({
      txt: document.body.innerText, svgFaca: document.querySelectorAll('#svgbox svg, #corte, #vinco').length,
      trava: !!document.querySelector('.faca-trava') && getComputedStyle(document.querySelector('.trava-msg')).display !== 'none',
      bsvg: !document.getElementById('b-svg').hidden, bpdf: document.getElementById('b-pdf').textContent, blobs: window.__blobs,
      over: document.documentElement.scrollWidth > innerWidth }));
    const ruim = [];
    if (!ass) {
      if (/Baixar PDF|Download PDF|Descargar PDF|Baixar SVG|Download SVG|Descargar SVG/.test(r.txt)) ruim.push('texto de download');
      if (r.svgFaca) ruim.push('svg da faca no DOM'); if (!r.trava) ruim.push('sem cadeado'); if (r.bsvg) ruim.push('botão svg visível');
      if (r.blobs.includes('application/pdf')) ruim.push('blob pdf');
      await pg.click('#b-pdf'); await pg.waitForTimeout(800); if (!/assinar|subscribe|suscribirse/.test(pg.url())) ruim.push('b-pdf não foi para assinar: ' + pg.url());
    } else {
      if (!r.svgFaca) ruim.push('assinante sem faca nítida'); if (r.trava) ruim.push('assinante com cadeado'); if (!r.bsvg) ruim.push('assinante sem SVG');
      const [d] = await Promise.all([pg.waitForEvent('download', { timeout: 5000 }).catch(() => null), pg.click('#b-pdf')]);
      if (!d) ruim.push('assinante não baixou PDF'); else { const p = await d.path(); const buf = fs.readFileSync(p); if (buf.slice(0, 4).toString() !== '%PDF') ruim.push('pdf inválido'); if (/gratis/.test(d.suggestedFilename())) ruim.push('nome gratis'); }
      const [d2] = await Promise.all([pg.waitForEvent('download', { timeout: 5000 }).catch(() => null), pg.click('#b-svg')]);
      if (!d2) ruim.push('assinante não baixou SVG');
    }
    if (r.over) ruim.push('rolagem lateral'); if (erros.length) ruim.push('erros JS: ' + erros.join(' | ').slice(0, 300));
    console.log(tag, ruim.length ? 'FALHA ' + ruim.join('; ') : 'OK', '| botão:', r.bpdf);
    if (ruim.length) falhas.push(tag);
    await ctx.close();
  }
  await b.close(); console.log('falhas', falhas.length);
})();
