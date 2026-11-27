/* MOLDERTO – catálogo: filtro por categoria + busca */
(async function () {
  const d = await mtCatalogo();
  const E = Object.fromEntries(d.estruturas.map(e => [e.c, e]));
  const q = new URLSearchParams(location.search);
  let cat = q.get('cat') || '', termo = q.get('q') || '', aba = q.get('ver') === 'estruturas' ? 'estruturas' : 'modelos', limite = 48;
  const elF = document.getElementById('filtros'), elG = document.getElementById('grade'), elN = document.getElementById('contagem'),
    elB = document.getElementById('busca'), elMais = document.getElementById('mais');
  elB.value = termo;
  if (elN && !document.querySelector('.aviso-arte')) { const av = document.createElement('p'); av.className = 'aviso-arte'; av.textContent = mtT('Arte ilustrativa – personalize com a sua marca'); elG.parentNode.insertBefore(av, elG); }
  const cats = ['', ...d.categorias];
  const casa = (x, t) => { if (!t.length) return true; const alvo = mtNorm(aba === 'modelos' ? [x.pt, x.en, x.es, x.id, x.cat, mtCatNome(x.cat), E[x.e].pt, mtNome(E[x.e]), x.C + 'x' + x.L + 'x' + x.A].join(' ') : [x.pt, x.en, x.es, x.c, x.cat, mtCatNome(x.cat), x.norma].join(' ')); return t.every(w => alvo.includes(w) || (w.length > 3 && alvo.includes(w.replace(/s$/, '')))); };
  const termos = () => mtNorm(termo).replace(/×/g, 'x').split(/\s+/).filter(Boolean);
  const contaCat = c => { const t = termos(); return (aba === 'modelos' ? d.modelos : d.estruturas).filter(x => (!c || x.cat === c) && casa(x, t)).length; };
  function chips() {
    elF.innerHTML = '';
    cats.forEach(c => {
      const b = document.createElement('button');
      b.className = 'chip'; b.type = 'button'; b.setAttribute('aria-pressed', c === cat);
      b.textContent = (c ? mtCatNome(c) : mtT('Todas')) + ' (' + contaCat(c) + ')';
      b.onclick = () => { cat = c; limite = 48; render(); };
      elF.appendChild(b);
    });
  }
  function url() {
    const p = new URLSearchParams();
    if (cat) p.set('cat', cat); if (termo) p.set('q', termo); if (aba === 'estruturas') p.set('ver', 'estruturas');
    history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : ''));
  }
  function card(href, img, titulo, med, cod, reserva) {
    const a = document.createElement('a'); a.className = 'card'; a.href = href;
    a.innerHTML = `<div class="img"><img loading="lazy" decoding="async" alt="" width="600" height="600" src="${img}"><span class="selo-card">PDF · SVG</span></div><div class="txt"><strong></strong><div class="med"></div><div class="cod"></div></div>`;
    const im = a.querySelector('img'); im.onerror = () => { const r = reserva.shift(); if (r) { if (r.endsWith('.svg')) im.className = 'faca'; im.src = r; } };
    a.querySelector('strong').textContent = titulo; a.querySelector('.med').textContent = med; a.querySelector('.cod').textContent = cod;
    return a;
  }
  function render() {
    chips(); url();
    document.querySelectorAll('.abas button').forEach(b => b.setAttribute('aria-selected', b.dataset.aba === aba));
    const t = termos();
    const lista = (aba === 'modelos' ? d.modelos : d.estruturas).filter(x => (!cat || x.cat === cat) && casa(x, t));
    elG.innerHTML = '';
    elN.textContent = lista.length + ' ' + mtT(aba === 'modelos' ? (lista.length === 1 ? 'modelo' : 'modelos') : (lista.length === 1 ? 'estrutura' : 'estruturas'));
    if (!lista.length) { elG.innerHTML = MT_LANG !== 'pt' ? '<div class="vazio">' + mtT('VAZIO') + '</div>' : '<div class="vazio">Nada encontrado para essa busca. Tente: <a href="?q=pizza">pizza</a>, <a href="?q=correio">correio</a>, <a href="?q=sacola">sacola</a>, <a href="?q=gaveta">gaveta</a> – ou <a href="/sob-medida">peça sob medida</a>.</div>'; elMais.hidden = true; return; }
    const frag = document.createDocumentFragment();
    lista.slice(0, limite).forEach(x => {
      if (aba === 'modelos') frag.appendChild(card(mtUrlModelo(x), '/mockups/' + x.id + '.webp', mtNome(x), [x.C, x.L, x.A].filter(Boolean).map(mtFmt).join(' × ') + ' mm', x.id + ' · ' + mtNome(E[x.e]), ['/mockups/' + x.e + '.webp', '/thumbs/' + x.e + '.svg']));
      else frag.appendChild(card(mtUrlEst(x), '/mockups/' + x.c + '.webp', mtNome(x), mtT('Medida livre') + ' · ' + mtCatNome(x.cat), x.c + (x.norma ? ' · ' + x.norma : ''), ['/thumbs/' + x.c + '.svg']));
    });
    elG.appendChild(frag);
    elMais.hidden = lista.length <= limite;
  }
  let tm; elB.addEventListener('input', () => { clearTimeout(tm); tm = setTimeout(() => { termo = elB.value.trim(); limite = 48; render(); }, 150); });
  elMais.onclick = () => { limite += 48; render(); };
  document.querySelectorAll('.abas button').forEach(b => b.onclick = () => { aba = b.dataset.aba; limite = 48; render(); });
  render();
})();
