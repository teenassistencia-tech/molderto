/* MOLDERTO – página do modelo: escolhe medidas, desenha a faca no navegador, baixa SVG/PDF */
(async function () {
  const CFG = window.MOLDERTO;
  const ROT_VAR = { visor: 'Visor (janela)', trava: 'Trava na lingueta', recorte: 'Recorte', tampa: 'Altura da tampa', dedo: 'Furo de dedo', frente: 'Frente',
    respiro: 'Respiro', abas: 'Abas', furo: 'Furo', fundo: 'Fundo', aba: 'Aba de fechar', fenda: 'Fenda', grade: 'Grade (colunas x linhas)', d: 'Diâmetro do furo',
    bolso: 'Bolsos', cartao: 'Encaixe de cartão', formato: 'Formato', dobra: 'Dobrada ao meio', camadas: 'Camadas', borda: 'Borda', testeira: 'Testeira', fecho: 'Fecho', alca: 'Alça', topo: 'Topo', telhado: 'Altura do telhado', inclinacao: 'Inclinação das paredes', janela: 'Janela (visor)', boca: 'Boca', fixacao: 'Fixação do cartão', cantos: 'Cantos', ombro: 'Altura do ombro', gargalo: 'Furo do gargalo', n: 'Número de faces' };
  const ROT_OP = { sim: 'Sim', nao: 'Não', retangular: 'Retangular', redondo: 'Redondo', encontro: 'Abas se encontram', sobrepostas: 'Abas sobrepostas', centro: 'Abas centrais',
    euro: 'Euro (gancho)', auto: 'Automático', total: 'Total (até embaixo)', reta: 'Reta', reversa: 'Reversa', bico: 'Bico', moeda: 'Moeda', nota: 'Nota', um: '1 bolso', dois: '2 bolsos',
    chanfrado: 'Chanfrado', arredondado: 'Arredondado', ilhos: 'Ilhós', '5': 'Furo de 5 mm', simples: 'Simples', dupla: 'Dupla', frente: 'Só na frente', ambas: 'Nas duas pontas',
    dobrada: 'Dobrada', quadrado: 'Quadrado', meia_lua: 'Meia-lua', dedo: 'Recorte de dedo', furos: 'Furos (cordão)', vazada: 'Vazada', sem: 'Sem alça', '1': '1', '2': '2', '3': '3', abas: 'Abas (fita)', encaixada: 'Tampa encaixada', encaixado: 'Encaixado (tampa + lingueta)', automatico: 'Automático', '15': '15°', recortada: 'Recortada (mais baixa na frente)', inclinada: 'Inclinada', ondulada: 'Ondulada', escalope: 'Escalope (meias-luas)', '4cantos': '4 cantos', '2cantos': '2 cantos', reto: 'Reto', petala: 'Pétala (4 pétalas)' };
  const $ = id => document.getElementById(id);
  const d = await mtCatalogo();
  const E = Object.fromEntries(d.estruturas.map(e => [e.c, e]));
  const q = new URLSearchParams(location.search);
  const SEL = window.MOLDERTO_SEL || {};
  const qid = SEL.id || q.get('id'), qe = SEL.e || q.get('e');
  const mod = qid ? d.modelos.find(m => m.id === qid.toUpperCase()) : null;
  const est = mod ? E[mod.e] : E[(qe || '').toUpperCase()];
  if (!est) { $('conteudo').innerHTML = '<div class="vazio"><h1>' + mtT('Modelo não encontrado') + '</h1><p><a class="btn btn-esc" href="' + mtRota('/catalogo') + '">' + mtT('Ver o catálogo') + '</a></p></div>'; return; }

  // ---------- cabeçalho
  const titulo = mod ? mtNome(mod) : mtNome(est);
  document.title = titulo + ' – ' + mtT('faca de embalagem') + ' | Molderto';
  $('t-nome').textContent = titulo;
  $('t-sub').textContent = mod ? (mod.id + ' · ' + est.c + ' – ' + mtNome(est)) : (est.c + (est.norma ? ' – ' + est.norma : ''));
  $('m-cat').textContent = mtCatNome(est.cat); $('m-cat').href = mtRota('/catalogo') + '?cat=' + encodeURIComponent(est.cat);
  $('m-nome').textContent = titulo;
  if (MT_LANG === 'pt' && !document.querySelector('link[rel=canonical]')) { const cn = document.createElement('link'); cn.rel = 'canonical'; cn.href = 'https://molderto.com' + (mod ? mtUrlModelo(mod) : mtUrlEst(est)); document.head.appendChild(cn); }
  if (mod && MT_LANG === 'pt') document.title = titulo + ' – faca ' + mtFmt(mod.C) + '×' + mtFmt(mod.L) + '×' + mtFmt(mod.A) + ' mm SVG/PDF | Molderto';
  const md = document.querySelector('meta[name=description]');
  if (md && MT_LANG !== 'pt') md.content = mtT('DESC').replace('%s', titulo.toLowerCase());
  else if (md) md.content = 'Faca (dieline) de ' + titulo.toLowerCase() + ' com medidas ajustáveis. Baixe em SVG e PDF, escala 1:1, corte e vinco separados.';

  // ---------- formulário
  const base = mod ? [mod.C, mod.L, mod.A] : est.sizes[1];
  const vIni = Object.assign({}, mod ? mod.v : {});
  const elC = $('f-C'), elL = $('f-L'), elA = $('f-A'), elT = $('f-t');
  document.body.classList.add('pg-modelo');
  const NOMES = { C: mtT('comprimento'), L: mtT('largura'), A: mtT('altura') };
  const desc = k => { const r = est.rot[k] || ''; const mm = r.match(/^[CLA] \((.+)\)$/); return (mm && MT_LANG === 'pt') ? mm[1] : NOMES[k]; };
  $('rot-dica').textContent = mtT('Medidas internas: ') + 'C = ' + desc('C') + (est.semL ? '' : ' · L = ' + (est.LigualC ? mtT('igual a C') : desc('L'))) + ' · A = ' + desc('A') + '.';
  elC.value = mtFmt(base[0]); elL.value = mtFmt(base[1]); elA.value = mtFmt(base[2]);
  if (est.semL) { elL.value = 0; $('campo-L').hidden = true; }
  if (est.LigualC) { elL.disabled = true; elL.value = elC.value; elC.addEventListener('input', () => elL.value = elC.value); }
  const tDef = est.t == null ? 1.5 : est.t;
  elT.value = mtFmt(q.get('t') ? mtNum(q.get('t')) : tDef);
  $('t-dica').textContent = mtT(tDef >= 1 ? 'Papelão ondulado: onda E ≈ 1,5 mm · onda B ≈ 3 mm · onda C ≈ 4 mm.' : 'Cartão: 250 g ≈ 0,3 mm · 300 g ≈ 0,4 mm · 350 g ≈ 0,45 mm.');
  $('m-mat').textContent = mtMat(mtAcentos(mod ? mod.mat : est.material));
  ['C', 'L', 'A'].forEach(k => { if (q.get(k)) ({ C: elC, L: elL, A: elA })[k].value = mtFmt(mtNum(q.get(k))); });

  const vbox = $('variacoes');
  const campos = [];
  est.vars.forEach(v => {
    const ini = q.get('v_' + v.k) || vIni[v.k] || v.def;
    const div = document.createElement('div'); div.className = 'campo';
    const id = 'v-' + v.k;
    div.innerHTML = `<label for="${id}"></label><select id="${id}"></select>`;
    div.querySelector('label').textContent = mtT(ROT_VAR[v.k] || v.k);
    const sel = div.querySelector('select');
    v.ops.forEach(o => { const op = document.createElement('option'); op.value = o; op.textContent = (v.k === 'inclinacao' && /^\d+$/.test(o)) ? o + '°' : (v.k === 'n') ? o + ' ' + mtT('faces') : mtT(ROT_OP[o] || o.replace(/_/g, ' ')); if (v.notas && v.notas[o]) op.textContent += ' – ' + v.notas[o].replace('>=', '≥'); sel.appendChild(op); });
    let livre = null;
    if (v.livre) {
      const op = document.createElement('option'); op.value = '__livre'; op.textContent = mtT('Outro valor') + ' (' + (/^graus/.test(v.livre) ? v.livre.replace(/^graus\s*\((.*)\)$/, '$1') + '°' : v.livre) + ')…'; sel.appendChild(op);
      livre = document.createElement('input'); livre.type = 'text'; livre.inputMode = v.livre === 'NxM' ? 'text' : 'decimal';
      livre.placeholder = v.livre === 'NxM' ? mtT('ex.: 3x2') : (/^graus/.test(v.livre) ? mtT('graus, ') + v.livre.replace(/^graus\s*\((.*)\)$/, '$1') : v.livre); livre.style.marginTop = '8px'; livre.setAttribute('aria-label', mtT(ROT_VAR[v.k] || v.k) + ' – ' + mtT('valor'));
      div.appendChild(livre);
    }
    if (v.ops.includes(ini)) sel.value = ini; else if (livre) { sel.value = '__livre'; livre.value = ini; }
    if (livre) { livre.hidden = sel.value !== '__livre'; sel.addEventListener('change', () => { livre.hidden = sel.value !== '__livre'; if (!livre.hidden) livre.focus(); }); }
    campos.push({ k: v.k, sel, livre, def: v.def });
    vbox.appendChild(div);
  });
  if (!est.vars.length) vbox.innerHTML = '<p class="muted pequeno" style="margin:0">' + mtT('Esta estrutura não tem variações.') + '</p>';

  function leitura() {
    const n = el => mtNum(el.value);
    const var_ = {};
    campos.forEach(c => {
      let v = c.sel.value === '__livre' ? String(c.livre.value).trim().replace(',', '.') : c.sel.value;
      if (v && v !== String(c.def)) var_[c.k] = v;
    });
    return { C: n(elC), L: est.LigualC ? n(elC) : n(elL), A: n(elA), t: n(elT), var: var_ };
  }

  // ---------- palco (zoom e arrasto)
  const palco = $('desenho'), box = $('svgbox');
  box.innerHTML = `<img src="/thumbs/${est.c}.svg" alt="${mtT('Prévia da faca')} ${mtNome(est)}" style="opacity:.35">`;
  let esc = 1, tx = 0, ty = 0;
  const aplica = () => { box.style.transform = `translate(${tx}px,${ty}px) scale(${esc})`; palco.classList.toggle('zoomado', esc > 1); };
  const zoom = (f, cx, cy) => {
    const r = box.getBoundingClientRect(), pr = palco.getBoundingClientRect();
    cx = cx == null ? pr.left + pr.width / 2 : cx; cy = cy == null ? pr.top + pr.height / 2 : cy;
    const ne = Math.min(12, Math.max(1, esc * f)); const k = ne / esc;
    tx = (tx + 12 + pr.left - cx) * k + cx - pr.left - 12; ty = (ty + 12 + pr.top - cy) * k + cy - pr.top - 12;
    esc = ne; if (esc === 1) { tx = ty = 0; } aplica();
  };
  $('z-mais').onclick = () => zoom(1.5); $('z-menos').onclick = () => zoom(1 / 1.5); $('z-0').onclick = () => { esc = 1; tx = ty = 0; aplica(); };
  palco.addEventListener('wheel', e => { if (modo3d) return; if (!e.ctrlKey && esc === 1 && e.deltaY > 0) return; e.preventDefault(); zoom(e.deltaY < 0 ? 1.2 : 1 / 1.2, e.clientX, e.clientY); }, { passive: false });
  const pts = new Map(); let dist0 = 0;
  palco.addEventListener('pointerdown', e => { if (e.target.closest('.zoom, .c3d, .ctl3d')) return; palco.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  palco.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return;
    const p0 = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) {
      const [a, b] = [...pts.values()]; const dd = Math.hypot(a[0] - b[0], a[1] - b[1]);
      if (dist0) zoom(dd / dist0, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); dist0 = dd;
    } else if (esc > 1) { tx += e.clientX - p0[0]; ty += e.clientY - p0[1]; aplica(); }
  });
  const solta = e => { pts.delete(e.pointerId); if (pts.size < 2) dist0 = 0; };
  palco.addEventListener('pointerup', solta); palco.addEventListener('pointercancel', solta);

  // ---------- vista 3D (prévia simplificada)
  let modo3d = false;
  const c3d = $('c3d'), ctl3d = $('ctl3d'), bF = $('v-faca'), b3 = $('v-3d');
  const p3d = (c3d && window.MtPrevia3D) ? MtPrevia3D(c3d, $('r3d')) : null;
  // vista "Caixa": foto da caixa montada com arte ilustrativa (mockups/g/<id>.webp, gerada por tools/vitrine)
  const mock = document.createElement('div'); mock.className = 'mock'; mock.id = 'mock';
  const mImg = document.createElement('img'); mImg.alt = mtT('Caixa montada com arte ilustrativa') + ' – ' + titulo; mImg.decoding = 'async';
  mImg.src = '/mockups/g/' + (mod ? mod.id : est.c) + '.webp';
  mImg.onerror = () => { if (!mImg.dataset.e) { mImg.dataset.e = 1; mImg.src = '/mockups/g/' + est.c + '.webp'; } else { mock.remove(); bC.remove(); vista('faca'); } };
  const mAv = document.createElement('small'); mAv.textContent = mtT('Arte ilustrativa – personalize com a sua marca');
  mock.append(mImg, mAv); palco.appendChild(mock);
  const bC = document.createElement('button'); bC.type = 'button'; bC.id = 'v-caixa'; bC.textContent = mtT('Caixa');
  if (bF) bF.parentNode.insertBefore(bC, bF);
  let modoV = 'caixa';
  function vista(m) {
    if (m === '3d' && !p3d) m = 'faca';
    modoV = m; const tres = m === '3d', cx = m === 'caixa'; modo3d = tres || cx;
    bC.setAttribute('aria-pressed', cx); if (bF) bF.setAttribute('aria-pressed', m === 'faca'); if (b3) b3.setAttribute('aria-pressed', tres);
    if (c3d) { c3d.hidden = !tres; ctl3d.hidden = !tres; }
    mock.hidden = !cx; box.style.visibility = (tres || cx) ? 'hidden' : ''; palco.querySelector('.zoom').hidden = tres || cx;
    palco.classList.toggle('modo3d', tres); palco.classList.toggle('modocaixa', cx); palco.parentNode.classList.toggle('modocaixa', cx);
    if (tres) p3d.mostrar();
  }
  const SEM3D = ['E0042', 'E0043', 'E0047', 'E0051'];   // dobras curvas: a prévia de painéis planos não representa
  if (b3 && (!p3d || SEM3D.includes(est.c))) b3.hidden = true;
  bC.onclick = () => vista('caixa'); if (bF) bF.onclick = () => vista('faca'); if (b3) b3.onclick = () => vista('3d');
  if (bF) bF.parentNode.hidden = false;
  $('form-medidas').addEventListener('submit', () => { if (modoV === 'caixa') vista('faca'); });
  vista('caixa');

  // ---------- gerador (Web Worker + Pyodide)
  const elCarr = $('carregando'), elMsg = $('carr-msg'), elErro = $('erro');
  const bSvg = $('b-svg'), bPdf = $('b-pdf'), bcPdf = $('bc-pdf'), btPdf = $('bt-pdf'), seloErro = $('selo-erro');
  const habilita = on => { bSvg.disabled = bPdf.disabled = bcPdf.disabled = !on; if (btPdf) btPdf.disabled = !on; };
  const campoEl = { C: elC, L: elL, A: elA };
  function mostraErro(txt, campos) {
    elCarr.hidden = true; elErro.hidden = false; elErro.textContent = txt;
    palco.classList.add('invalido'); seloErro.hidden = false; habilita(false);
    Object.entries(campoEl).forEach(([k, el]) => el.setAttribute('aria-invalid', campos && campos.includes(k) ? 'true' : 'false'));
  }
  function limpaErro() { elErro.hidden = true; palco.classList.remove('invalido'); seloErro.hidden = true; Object.values(campoEl).forEach(el => el.setAttribute('aria-invalid', 'false')); }
  function traduzErro(msg) {
    const r = leitura(), ruins = [], partes = [];
    const re = /\b([CLA]) (\d+(?:[.,]\d+)?)/g; let mm;
    if (/minimo/i.test(msg)) while ((mm = re.exec(msg))) { const k = mm[1], v = mtNum(mm[2]); if (r[k] < v) { ruins.push(k); partes.push((NOMES[k][0].toUpperCase() + NOMES[k].slice(1)) + ' (' + k + ') ' + mtT('mínimo') + ': ' + mtFmt(v) + ' mm'); } }
    if (partes.length) return [partes.join('. ') + '.', ruins];
    return [mtT('Não deu para desenhar com essas medidas: ') + mtAcentos(msg).replace(/^(.)/, c => c.toUpperCase()) + (/[.!]$/.test(msg) ? '' : '.'), []];
  }
  let ult = null, seq = 0, pronto = false, pendente = null;
  let w;
  function novoWorker() {
    pronto = false;
    w = new Worker('/assets/worker.js?v=' + CFG.VERSAO);
    w.postMessage({ tipo: 'iniciar', base: CFG.PYODIDE_URL, versao: CFG.VERSAO });
    w.onerror = () => { elMsg.textContent = mtT('Não foi possível carregar o gerador neste navegador. Atualize a página ou tente outro navegador.'); };
    w.onmessage = recebe;
  }
  function recebe(ev) {
    const m = ev.data;
    if (m.tipo === 'status') elMsg.textContent = mtT(m.msg);
    else if (m.tipo === 'pronto') { pronto = true; if (!ult) gerar(); else elCarr.hidden = true; }
    else if (m.tipo === 'erro') {
      if (m.id !== seq) return;
      const fatal = /fatal|Topology|CppException/i.test(m.msg);
      if (fatal) mostraErro(mtT('Não deu para desenhar com essas medidas (falha de geometria). Ajuste um pouco as medidas e tente de novo.'));
      else if (!m.id) mostraErro(mtT('Erro ao carregar o gerador: ') + m.msg);
      else { const [t, c] = traduzErro(m.msg); mostraErro(t, c); }
      if (fatal) { w.terminate(); novoWorker(); }
    } else if (m.tipo === 'faca') {
      if (m.id !== seq) return;
      ult = m; elCarr.hidden = true; limpaErro();
      box.innerHTML = m.svg.replace(/<\?xml[^>]*>/, '');
      const s = box.querySelector('svg'); s.removeAttribute('width'); s.removeAttribute('height'); s.setAttribute('preserveAspectRatio', 'xMidYMid meet');
      s.setAttribute('role', 'img'); s.setAttribute('aria-label', mtT('Faca planificada de ') + titulo);
      habilita(true);
      info(m);
      if (p3d) p3d.dados(m.p3d);
    }
  }
  novoWorker();
  function info(m) {
    const L = m.legenda;
    const plan = L.filter(s => /planificado/.test(s)), fol = L.filter(s => /folha minima/.test(s));
    const dl = $('info');
    const r = leitura();
    let h = `<dt>${mtT('Medida interna')}</dt><dd>${mtFmt(r.C)} × ${mtFmt(r.L)} × ${mtFmt(r.A)} mm</dd><dt>${mtT('Espessura')}</dt><dd>${mtFmt(m.t)} mm</dd>`;
    plan.forEach((s, i) => {
      const mm = s.match(/^(.*?): planificado ([\d.]+) x ([\d.]+)/);
      const f = (fol[i] || '').match(/folha minima: (\d+) x (\d+) mm \((.+)\)/);
      if (mm) h += `<dt>${plan.length > 1 ? mtT('Peça ') + mm[1] : mtT('Planificado')}</dt><dd>${mtFmt(+mm[2])} × ${mtFmt(+mm[3])} mm</dd>`;
      if (f) h += `<dt>${mtT('Folha mínima')}</dt><dd>${f[1]} × ${f[2]} mm (${f[3]})</dd>`;
    });
    dl.innerHTML = h;
    const ol = $('montagem'); ol.innerHTML = '';
    m.montagem.forEach(s => { const li = document.createElement('li'); li.textContent = mtAcentos(s); ol.appendChild(li); });
    if (MT_LANG !== 'pt' && m.montagem.length) { const li = document.createElement('p'); li.className = 'muted pequeno'; li.textContent = mtT('Montagem em português por enquanto.'); ol.prepend(li); }
  }
  function gerar() {
    const r = leitura();
    if (![r.C, r.L, r.A, r.t].every(Number.isFinite) || r.C <= 0 || r.A <= 0 || r.t <= 0 || r.L < 0) {
      mostraErro(mtT('Preencha as medidas em milímetros, só com números (ex.: 120 ou 120,5).'), ['C', 'L', 'A'].filter(k => !(Number.isFinite(r[k]) && r[k] >= (k === 'L' ? 0 : 0.01)))); return; }
    const grandes = ['C', 'L', 'A'].filter(k => r[k] > 1500);
    if (grandes.length) { mostraErro(mtT('Medida acima de 1500 mm. Para peças maiores, peça sob medida.'), grandes); return; }
    if (r.t > 12) { mostraErro(mtT('Espessura acima de 12 mm: confira o valor (use mm, ex.: 0,4 para cartão 300 g).')); return; }
    if (!pronto) return;
    seq++; elCarr.hidden = false; elMsg.textContent = mtT('Desenhando a faca…');
    w.postMessage({ tipo: 'gerar', id: seq, mod: est.mod, C: r.C, L: r.L, A: r.A, t: r.t, var: r.var });
    const p = new URLSearchParams(SEL.id || SEL.e ? {} : (mod ? { id: mod.id } : { e: est.c }));
    if (!mod || r.C !== mod.C || r.L !== mod.L || r.A !== mod.A) { p.set('C', r.C); p.set('L', r.L); p.set('A', r.A); }
    if (r.t !== tDef) p.set('t', r.t);
    Object.entries(r.var).forEach(([k, v]) => { if (!mod || mod.v[k] !== v) p.set('v_' + k, v); });
    const ps = p.toString(); history.replaceState(null, '', location.pathname + (ps ? '?' + ps : ''));
  }
  let tm; const agenda = () => { clearTimeout(tm); tm = setTimeout(gerar, 500); };
  document.querySelectorAll('#form-medidas input, #form-medidas select').forEach(el => el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', agenda));
  $('form-medidas').addEventListener('submit', e => { e.preventDefault(); gerar(); });

  function baixa(blob, nome) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = nome;
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  }
  bSvg.onclick = () => ult && baixa(new Blob([ult.svg], { type: 'image/svg+xml' }), 'molderto_' + ult.nome + '_gratis.svg');
  bPdf.onclick = () => ult && baixa(new Blob([ult.pdf], { type: 'application/pdf' }), 'molderto_' + ult.nome + '_gratis.pdf');
  bcPdf.onclick = () => bPdf.click(); if (btPdf) btPdf.onclick = () => bPdf.click();
  $('bc-med').onclick = e => { e.preventDefault(); $('form-medidas').scrollIntoView({ behavior: 'smooth', block: 'start' }); setTimeout(() => elC.focus({ preventScroll: true }), 400); };
})();
