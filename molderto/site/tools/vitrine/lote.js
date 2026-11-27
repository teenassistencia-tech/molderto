// MOLDERTO – vitrine: renderiza mockups em lote. node lote.js <dados_dir> <saida_dir> <tamanhos ex 1200,600> [ids... | E* | MD*]
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [, , DADOS, SAIDA, TAMS, ...IDS] = process.argv; const ROOT = __dirname;
const tipos = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.woff2': 'font/woff2', '.json': 'application/json' };
const srv = http.createServer((q, s) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p.startsWith('/three/')) p = '/node_modules' + p;
  const f = path.join(ROOT, p); fs.readFile(f, (e, b) => { if (e) { s.writeHead(404); s.end(); return; } s.writeHead(200, { 'Content-Type': tipos[path.extname(f)] || 'application/octet-stream' }); s.end(b); }); });
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port;
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: 1300, height: 1300 } });
  pg.on('console', m => { if (m.type() === 'error') console.log('JS', m.text()); }); pg.on('pageerror', e => console.log('ERRO', e.message));
  await pg.goto(`http://localhost:${port}/render.html`); await pg.waitForFunction('window.mtPronto');
  let ids = fs.readdirSync(DADOS).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5)).sort();
  if (IDS.length) ids = ids.filter(i => IDS.includes(i) || (IDS.includes('E*') && i.startsWith('E')) || (IDS.includes('MD*') && i.startsWith('MD')));
  const tams = TAMS.split(',').map(Number); fs.mkdirSync(SAIDA, { recursive: true });
  const kits = {}; let n = 0, t0 = Date.now();
  for (const id of ids) {
    const d = JSON.parse(fs.readFileSync(path.join(DADOS, id + '.json')));
    for (const S of tams) {
      try {
        const r = await pg.evaluate(([d, S]) => window.mtRender(d, { size: S, q: S > 800 ? .82 : .8 }), [d, S]);
        fs.writeFileSync(path.join(SAIDA, `${id}${S === tams[0] ? '' : '_' + S}.webp`), Buffer.from(r.url.split(',')[1], 'base64')); kits[id] = r.kit;
      } catch (e) { console.log('FALHA', id, S, e.message.slice(0, 200)); }
    }
    if (++n % 50 === 0) console.log(n, '/', ids.length, ((Date.now() - t0) / n / 1000).toFixed(2) + ' s/modelo');
  }
  const kf = path.join(SAIDA, 'kits.json'); let old = {}; try { old = JSON.parse(fs.readFileSync(kf)); } catch (e) {}
  fs.writeFileSync(kf, JSON.stringify(Object.assign(old, kits))); console.log('feito', n, ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  await br.close(); srv.close();
})();
