const { chromium } = require('playwright');
const [, , BASE, OUT] = process.argv;
(async () => {
  const br = await chromium.launch(); const r = [];
  for (const [nome, url, w, h] of [['cat1280', '/catalogo', 1280, 900], ['cat390', '/catalogo', 390, 844], ['mod1280', '/faca/md-0303-sacola-m-loja-de-roupa', 1280, 860], ['mod390', '/faca/md-0188-caixa-de-pizza-media-30-cm', 390, 844], ['home390', '/', 390, 844], ['home1280', '/', 1280, 900], ['enCat', '/en/catalog', 1280, 900], ['esMod', '/es/modelo?id=MD-0617', 390, 844]]) {
    const pg = await br.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const erros = []; pg.on('pageerror', e => erros.push(e.message));
    await pg.goto(BASE + url, { waitUntil: 'networkidle' }).catch(e => erros.push(e.message)); await pg.waitForTimeout(1500);
    await pg.screenshot({ path: `${OUT}/${nome}.png`, fullPage: nome.startsWith('home') ? false : false });
    const largura = await pg.evaluate(() => document.documentElement.scrollWidth);
    r.push([nome, 'erros:' + erros.length, erros.slice(0, 2).join(' | '), 'scrollW:' + largura]); await pg.close();
  }
  console.log(r.map(x => x.join(' ')).join('\n')); await br.close();
})();
