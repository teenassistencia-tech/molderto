/* MOLDERTO – vitrine: dobra a caixa (painéis do gerador) em three.js, aplica a arte da "marca fictícia"
   desenhada na faca plana (mesma posição dos painéis = UV) e fotografa em 3/4 com sombra suave. */
import * as THREE from '/three/build/three.module.js';

const AJUSTE = window.MT_AJUSTE || {};   // por estrutura: {up:'art'|'n'|[x,y,z], frente:'principal'|painel, az, el, pecas:{id:{off:[x,y,z]}}}

// ---------- 1. arte na faca plana ----------
function polyPath(c, pts, tx) { c.beginPath(); pts.forEach((p, i) => { const [x, y] = tx(p); i ? c.lineTo(x, y) : c.moveTo(x, y); }); c.closePath(); }
function centroide(pts) { let a = 0, cx = 0, cy = 0; for (let i = 0; i < pts.length; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[(i + 1) % pts.length], f = x0 * y1 - x1 * y0; a += f; cx += (x0 + x1) * f; cy += (y0 + y1) * f; }
  if (Math.abs(a) < 1e-9) { const n = pts.length; return [pts.reduce((s, p) => s + p[0], 0) / n, pts.reduce((s, p) => s + p[1], 0) / n]; } return [cx / (3 * a), cy / (3 * a)]; }

function ajustaTexto(c, txt, fonte, peso, maxW, maxH) {
  let s = maxH; c.font = `${peso} ${s}px "${fonte}"`; const w = c.measureText(txt).width; if (w > maxW) s = s * maxW / w; return Math.max(1, s);
}
function quebra(c, txt, fonte, peso, maxW, maxH) {   // nome em 1 ou 2 linhas, o que der maior
  const s1 = ajustaTexto(c, txt, fonte, peso, maxW, maxH);
  const ws = txt.split(' '); if (ws.length < 2) return { linhas: [txt], s: s1 };
  let best = { linhas: [txt], s: s1 };
  for (let i = 1; i < ws.length; i++) { const a = ws.slice(0, i).join(' '), b = ws.slice(i).join(' ');
    const s = Math.min(ajustaTexto(c, a, fonte, peso, maxW, maxH / 2.15), ajustaTexto(c, b, fonte, peso, maxW, maxH / 2.15));
    if (s > best.s * 1.12) best = { linhas: [a, b], s }; }
  return best;
}

function lum(h) { const n = parseInt(h.slice(1), 16), r = (n >> 16) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255; return .2126 * r + .7152 * g + .0722 * b; }
function sobre(k, fundo) {   // cor de texto legível sobre 'fundo' (a mais contrastante da paleta)
  return [k.tinta, k.bg, k.d1, '#222222', '#FFFFFF'].map(c => [c, Math.abs(lum(c) - lum(fundo))]).sort((a, b) => b[1] - a[1]).find(x => x[1] > .45)?.[0] || (lum(fundo) > .5 ? '#222222' : '#FFFFFF');
}
const _rc = document.createElement('canvas'), _N = 40; _rc.width = _rc.height = _N; const _rx = _rc.getContext('2d', { willReadFrequently: true });
function melhorRet(loc, obst, x0, y0, x1, y1, margem) {
  const N = _N, sx = N / (x1 - x0), sy = N / (y1 - y0);
  _rx.setTransform(1, 0, 0, 1, 0, 0); _rx.clearRect(0, 0, N, N); _rx.setTransform(sx, 0, 0, sy, -x0 * sx, -y0 * sy);
  _rx.fillStyle = '#fff'; _rx.beginPath(); loc.forEach(([x, y], i) => i ? _rx.lineTo(x, y) : _rx.moveTo(x, y)); _rx.closePath(); _rx.fill();
  _rx.fillStyle = '#000'; _rx.strokeStyle = '#000'; _rx.lineWidth = margem * 2;
  obst.forEach(o => { _rx.beginPath(); o.forEach(([x, y], i) => i ? _rx.lineTo(x, y) : _rx.moveTo(x, y)); _rx.closePath(); _rx.fill(); _rx.stroke(); });
  const px = _rx.getImageData(0, 0, N, N).data, P = new Int32Array((N + 1) * (N + 1));
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const ok = px[(j * N + i) * 4] > 200 && px[(j * N + i) * 4 + 3] > 200 ? 1 : 0; P[(j + 1) * (N + 1) + i + 1] = ok + P[j * (N + 1) + i + 1] + P[(j + 1) * (N + 1) + i] - P[j * (N + 1) + i]; }
  const cw = (x1 - x0) / N, ch = (y1 - y0) / N; let best = null;
  for (let j0 = 0; j0 < N; j0++) for (let j1 = j0 + 1; j1 <= N; j1++) for (let i0 = 0; i0 < N; i0++) for (let i1 = i0 + 1; i1 <= N; i1++) {
    const n = (i1 - i0) * (j1 - j0), s = P[j1 * (N + 1) + i1] - P[j0 * (N + 1) + i1] - P[j1 * (N + 1) + i0] + P[j0 * (N + 1) + i0];
    if (s < n) break;
    const w = (i1 - i0) * cw, h = (j1 - j0) * ch, asp = Math.min(w, h) / Math.max(w, h);
    const sc = w * h * Math.min(1, asp / .5) * (1 + .15 * ((j0 + j1) / 2 < N / 2 ? 1 : 0));
    if (!best || sc > best.sc) best = { sc, w, h, x: x0 + (i0 + i1) / 2 * cw, y: y0 + (j0 + j1) / 2 * ch };
  }
  return best || { w: (x1 - x0) * .8, h: (y1 - y0) * .8, x: (x0 + x1) / 2, y: (y0 + y1) / 2 };
}
function desenhaFace(c, k, f, tx, kpx, principal, idx, obst) {
  // sistema local: origem no centro da área segura, "para cima" da caixa montada = -Y local
  const seg = f.segura.length > 2 ? f.segura : null; if (!seg) return;
  const [ux, uy] = f.para_cima, th = Math.atan2(ux, uy);
  const cc = centroide(seg), [cx, cy] = tx(cc);
  const loc = seg.map(p => { const [x, y] = tx(p), dx = x - cx, dy = y - cy; return [dx * Math.cos(-th) - dy * Math.sin(-th), dx * Math.sin(-th) + dy * Math.cos(-th)]; });
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; loc.forEach(([x, y]) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); });
  // retângulo útil: maior retângulo (proporção razoável) dentro da área segura e fora de janelas/furos/cola
  let W, H, ox, oy;
  if (window._mtArte) {
    const area = Math.abs(loc.reduce((s, p, i) => { const q = loc[(i + 1) % loc.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2;
    const fill = Math.min(1, area / ((x1 - x0) * (y1 - y0) || 1));
    W = (x1 - x0) * (fill < .8 ? .62 : .92); H = (y1 - y0) * (fill < .8 ? .55 : .9);
    ox = (x0 + x1) / 2; oy = (y0 + y1) / 2 + (fill < .8 ? (y1 - y0) * .1 : 0) + (window._mtArte[2] ? (y1 - y0) * window._mtArte[2] : 0);
  } else {
    const toLoc = p => { const [x, y] = tx(p), dx = x - cx, dy = y - cy; return [dx * Math.cos(-th) - dy * Math.sin(-th), dx * Math.sin(-th) + dy * Math.cos(-th)]; };
    const r = melhorRet(loc, (obst || []).map(o => o.map(toLoc)), x0, y0, x1, y1, 3 * kpx);
    W = r.w * .94; H = r.h * .94; ox = r.x; oy = r.y;
  }
  if (window._mtArte) { W *= window._mtArte[0]; H *= window._mtArte[1]; }
  if (W < 6 * kpx || H < 6 * kpx) return;
  const SCRIPT = ['Great Vibes', 'Sacramento', 'Dancing Script'];
  if (SCRIPT.includes(k.f1) && (!principal || W / kpx < 48)) k = Object.assign({}, k, { f1: k.f2 });
  c.save(); c.translate(cx, cy); c.rotate(th); c.translate(ox, oy);
  const ink = sobre(k, k.et), inkBg = sobre(k, k.bg);
  if (principal) {
    const est = k.estilo, curto = Math.min(W, H);
    // etiqueta / selo
    c.fillStyle = k.et;
    if (est === 'selo') { const r = curto * .46; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.strokeStyle = k.d1; c.lineWidth = r * .04; c.beginPath(); c.arc(0, 0, r * .9, 0, 7); c.stroke();
      c.save(); c.translate(0, -r * .38); c.scale(r / 160, r / 160); (window.MtIcone[k.icone] || window.MtIcone.estrela)(c, k); c.restore();
      const q = quebra(c, k.nome, k.f1, 400, r * 1.5, r * .5); c.fillStyle = ink; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.font = `400 ${q.s}px "${k.f1}"`; q.linhas.forEach((l, i) => c.fillText(l, 0, r * .12 + (i - (q.linhas.length - 1) / 2) * q.s * 1.02));
      const s2 = ajustaTexto(c, k.slogan.toUpperCase(), k.f2, 600, r * 1.15, r * .1); c.font = `600 ${s2}px "${k.f2}"`; c.fillStyle = k.d1; c.fillText(k.slogan.toUpperCase(), 0, r * .62);
    } else if (est === 'faixa') { const bh = Math.min(H * .5, W * .55); c.fillRect(-W / 2 - 50 * kpx, -bh / 2, W + 100 * kpx, bh);
      c.fillStyle = k.d1; c.fillRect(-W / 2 - 50 * kpx, -bh / 2, W + 100 * kpx, bh * .05); c.fillRect(-W / 2 - 50 * kpx, bh / 2 - bh * .05, W + 100 * kpx, bh * .05);
      const ic = bh * .55; c.save(); c.translate(-W / 2 + ic * .7, 0); c.scale(ic / 100, ic / 100); (window.MtIcone[k.icone] || window.MtIcone.estrela)(c, k); c.restore();
      const tw = W - ic * 1.5, q = quebra(c, k.nome, k.f1, 400, tw * .95, bh * .62); c.fillStyle = ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `400 ${q.s}px "${k.f1}"`;
      const xc = -W / 2 + ic * 1.4 + tw / 2; q.linhas.forEach((l, i) => c.fillText(l, xc, -bh * .08 + (i - (q.linhas.length - 1) / 2) * q.s));
      const s2 = ajustaTexto(c, k.slogan, k.f2, 500, tw * .9, bh * .14); c.font = `500 ${s2}px "${k.f2}"`; c.fillStyle = k.d1; c.fillText(k.slogan, xc, bh * .34);
    } else if (est === 'canto') {   // nome grande embaixo, ícone em cima, sem etiqueta
      const ic = Math.min(W, H) * .42; c.save(); c.translate(0, -H * .18); c.globalAlpha = 1; c.fillStyle = k.et; c.beginPath(); c.arc(0, 0, ic * .62, 0, 7); c.fill(); c.scale(ic / 100, ic / 100); (window.MtIcone[k.icone] || window.MtIcone.estrela)(c, k); c.restore();
      const q = quebra(c, k.nome, k.f1, 400, W * .96, H * .32); c.fillStyle = inkBg; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `400 ${q.s}px "${k.f1}"`;
      q.linhas.forEach((l, i) => { const y = H * .2 + (i - (q.linhas.length - 1) / 2) * q.s; c.fillText(l, 0, y); });
      const s2 = ajustaTexto(c, k.slogan, k.f2, 500, W * .8, H * .07); c.font = `500 ${s2}px "${k.f2}"`; c.fillStyle = inkBg; c.fillText(k.slogan, 0, H * .2 + q.s * q.linhas.length * .5 + s2 * 1.1);
    } else {   // centro: cartão retangular arredondado
      const bw = W * .9, bh = Math.min(H * .78, bw * 1.1), rr = Math.min(bw, bh) * .12;
      c.beginPath(); c.roundRect(-bw / 2, -bh / 2, bw, bh, rr); c.fill(); c.strokeStyle = k.d1; c.lineWidth = Math.min(bw, bh) * .025; c.beginPath(); c.roundRect(-bw / 2 + bw * .05, -bh / 2 + bw * .05, bw * .9, bh - bw * .1, rr * .7); c.stroke();
      const ic = Math.min(bw, bh) * .3; c.save(); c.translate(0, -bh * .22); c.scale(ic / 100, ic / 100); (window.MtIcone[k.icone] || window.MtIcone.estrela)(c, k); c.restore();
      const q = quebra(c, k.nome, k.f1, 400, bw * .8, bh * .3); c.fillStyle = ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `400 ${q.s}px "${k.f1}"`;
      q.linhas.forEach((l, i) => c.fillText(l, 0, bh * .1 + (i - (q.linhas.length - 1) / 2) * q.s));
      const s2 = ajustaTexto(c, k.slogan.toUpperCase(), k.f2, 600, bw * .75, bh * .06); c.font = `600 ${s2}px "${k.f2}"`; c.fillStyle = k.d1; c.fillText(k.slogan.toUpperCase(), 0, bh * .33);
    }
  } else {
    // faces secundárias: alterna nome pequeno / ícone / slogan (texto deitado se a face for estreita e alta)
    const tipo = idx % 3;
    c.textAlign = 'center'; c.textBaseline = 'middle';
    if (tipo === 1 || Math.min(W, H) < 14 * kpx) {
      const ic = Math.min(W, H) * .5; if (ic > 5 * kpx) { c.save(); c.globalAlpha = .95; c.scale(ic / 100, ic / 100); (window.MtIcone[k.icone] || window.MtIcone.estrela)(c, k); c.restore(); }
    } else {
      const deitado = H > W * 1.6; if (deitado) { c.rotate(-Math.PI / 2); [W, H] = [H, W]; }
      const txt = tipo === 0 ? k.nome : k.slogan, f = tipo === 0 ? k.f1 : k.f2, peso = tipo === 0 ? 400 : 600;
      const s = ajustaTexto(c, txt, f, peso, W * .8, Math.min(H * .32, 18 * kpx)); c.font = `${peso} ${s}px "${f}"`;
      c.fillStyle = k.et; const tw = c.measureText(txt).width; c.beginPath(); c.roundRect(-tw / 2 - s * .5, -s * .75, tw + s, s * 1.5, s * .3); c.fill();
      c.fillStyle = ink; c.fillText(txt, 0, s * .05);
    }
  }
  c.restore();
}

function areaPol(q) { return Math.abs(q.reduce((s, p, i) => { const r = q[(i + 1) % q.length]; return s + p[0] * r[1] - r[0] * p[1]; }, 0)) / 2; }
function folhaArte(peca, k, maxPx) {
  if (!peca.arte.length && peca.paineis.length) {
    const p = peca.paineis.slice().sort((a, b) => areaPol(b.plano) - areaPol(a.plano))[0];
    peca = Object.assign({}, peca, { arte: [{ painel: p.id, para_cima: [0, 1], principal: true, lado: 'frente', segura: p.plano }] });
  }
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  peca.paineis.forEach(p => p.plano.forEach(([x, y]) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }));
  x0 -= 2; y0 -= 2; x1 += 2; y1 += 2;
  const kpx = maxPx / Math.max(x1 - x0, y1 - y0), W = Math.ceil((x1 - x0) * kpx), H = Math.ceil((y1 - y0) * kpx);
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  const tx = ([x, y]) => [(x - x0) * kpx, (y1 - y) * kpx];
  c.fillStyle = k.bg; c.fillRect(0, 0, W, H);
  // tamanho do módulo do padrão: proporcional à caixa (fica parecido em caixas grandes e pequenas)
  const tam = Math.max(...peca.paineis.filter(p => p.papel === 'face').map(p => { let a = 1e9, b = -1e9; p.plano.forEach(q => { a = Math.min(a, q[0]); b = Math.max(b, q[0]); }); return b - a; }), 30);
  window.MtPadrao(c, k, W, H, Math.max(14, Math.min(60, tam * .22)) * kpx);
  // faixa de cor de destaque na base/topo de cada face (dá cara de embalagem)
  peca.arte.forEach((f, i) => {
    const p = peca.paineis.find(q => q.id === f.painel); if (!p) return;
    c.save(); polyPath(c, p.plano, tx); c.clip();
    const [ux, uy] = f.para_cima, th = Math.atan2(ux, uy), [cx, cy] = tx(centroide(p.plano));
    c.translate(cx, cy); c.rotate(th);
    let r = 0; p.plano.forEach(q => { const [x, y] = tx(q); r = Math.max(r, Math.hypot(x - cx, y - cy)); });
    c.fillStyle = k.d1; c.globalAlpha = .95; c.fillRect(-r, r * .62 + (k.seed % 3) * r * .04, 2 * r, r);
    c.fillStyle = k.d2; c.fillRect(-r, r * .58 + (k.seed % 3) * r * .04, 2 * r, r * .04);
    c.restore();
  });
  const outras = peca.arte.filter(f => !f.principal);
  const obst = peca.furos.concat(peca.sem_arte.filter(s => s.tipo !== 'escondido_aceita_sangria').map(s => s.poly));
  peca.arte.forEach((f, i) => {
    const p = peca.paineis.find(q => q.id === f.painel); if (!p || f.lado === 'verso') return;
    c.save(); polyPath(c, p.plano, tx); c.clip(); desenhaFace(c, k, f, tx, kpx, f.principal, outras.indexOf(f), obst); c.restore();
  });
  // cola e janelas/furos: sem tinta (papel) / vazado (escuro)
  peca.sem_arte.filter(s => s.tipo === 'proibido').forEach(s => { c.fillStyle = '#EDE9E1'; polyPath(c, s.poly, tx); c.fill(); });
  const areaP = q => Math.abs(q.reduce((s, p, i) => { const r = q[(i + 1) % q.length]; return s + p[0] * r[1] - r[0] * p[1]; }, 0)) / 2;
  peca.furos.forEach(f => {
    if (areaP(f) > 500 && !window._mtFurosEscuros) {   // janela (visor): acetato transparente com reflexo
      c.save(); polyPath(c, f, tx); c.clip(); const [a, b] = [tx(f[0]), tx(centroide(f))];
      let mnx = 1e9, mny = 1e9, mxx = -1e9, mxy = -1e9; f.forEach(p => { const [x, y] = tx(p); mnx = Math.min(mnx, x); mny = Math.min(mny, y); mxx = Math.max(mxx, x); mxy = Math.max(mxy, y); });
      const g = c.createLinearGradient(mnx, mny, mxx, mxy); g.addColorStop(0, '#C9D3D8'); g.addColorStop(.45, '#E9EEF0'); g.addColorStop(.5, '#F7F9FA'); g.addColorStop(.58, '#DCE3E7'); g.addColorStop(1, '#BFC9CF');
      c.fillStyle = g; c.fillRect(mnx, mny, mxx - mnx, mxy - mny); c.restore();
      c.strokeStyle = 'rgba(0,0,0,.18)'; c.lineWidth = Math.max(1, kpx * .6); polyPath(c, f, tx); c.stroke();
    } else { c.fillStyle = window._mtFurosEscuros ? '#4A423B' : '#2A2622'; polyPath(c, f, tx); c.fill(); }
  });
  return { cv, x0, y0, x1, y1 };
}

// ---------- 2. cena 3D ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: false });
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.NeutralToneMapping || THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
document.body.appendChild(renderer.domElement);

function subdivide(g, maxLen) {
  g = g.index ? g.toNonIndexed() : g; let P = Array.from(g.attributes.position.array), UV = Array.from(g.attributes.uv.array), mudou = true, it = 0;
  while (mudou && it++ < 12) { mudou = false; const P2 = [], U2 = [];
    for (let t = 0; t < P.length / 9; t++) {
      const v = [0, 1, 2].map(i => P.slice(t * 9 + i * 3, t * 9 + i * 3 + 3)), u = [0, 1, 2].map(i => UV.slice(t * 6 + i * 2, t * 6 + i * 2 + 2));
      const L = [0, 1, 2].map(i => Math.hypot(...v[i].map((a, k) => a - v[(i + 1) % 3][k])));
      const i = L.indexOf(Math.max(...L));
      if (L[i] <= maxLen) { v.forEach(q => P2.push(...q)); u.forEach(q => U2.push(...q)); continue; }
      mudou = true; const j = (i + 1) % 3, o = (i + 2) % 3, m = v[i].map((a, k) => (a + v[j][k]) / 2), mu = u[i].map((a, k) => (a + u[j][k]) / 2);
      P2.push(...v[i], ...m, ...v[o]); U2.push(...u[i], ...mu, ...u[o]); P2.push(...m, ...v[j], ...v[o]); U2.push(...mu, ...u[j], ...u[o]);
    } P = P2; UV = U2; }
  const n = new THREE.BufferGeometry(); n.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); n.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); return n;
}
function mat4(M) { const m = new THREE.Matrix4(); m.set(...M); return m; }

window.mtRender = async function (d, opts) {
  const S = opts.size || 1200, aj = Object.assign({}, AJUSTE[d.e] || {}, opts.aj || {});
  renderer.setPixelRatio(1); renderer.setSize(S, S);
  const k = window.MtKit(d.id, d.nome, d.cat, opts.tema); window._mtArte = aj.arte || null; window._mtFurosEscuros = !!aj.furosEscuros;
  await Promise.all([k.f1, k.f2].map(f => document.fonts.load(`400 40px "${f}"`).catch(() => 0)));
  await Promise.all([k.f1, k.f2].map(f => document.fonts.load(`600 40px "${f}"`).catch(() => 0)));
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#F2F0EB');
  const grupo = new THREE.Group(); scene.add(grupo);
  const kraft = d.t >= 1 ? '#C59B6D' : '#E6E0D4';
  const meshes = [];
  const pecas = d.pecas.filter(p => !(aj.sem || []).includes(p.id));
  pecas.forEach((pc, ip) => {
    const fa = folhaArte(pc, k, S >= 1000 ? 2400 : 1600);
    const tex = new THREE.CanvasTexture(fa.cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const frente = new THREE.MeshStandardMaterial({ map: tex, roughness: .62, metalness: 0, side: THREE.FrontSide });
    const verso = new THREE.MeshStandardMaterial({ color: kraft, roughness: .9, side: THREE.BackSide });
    const off = (aj.pecas && aj.pecas[pc.id] && aj.pecas[pc.id].M) ? mat4(aj.pecas[pc.id].M) : null;
    const pg = new THREE.Group(); grupo.add(pg);
    pc.paineis.forEach(p => {
      if ((aj.esconder || []).includes(p.id)) return;
      const sh = new THREE.Shape(p.plano.map(([x, y]) => new THREE.Vector2(x, y)));
      const g = new THREE.ShapeGeometry(sh);
      const pos = g.attributes.position, uv = g.attributes.uv;
      for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) - fa.x0) / (fa.x1 - fa.x0), (pos.getY(i) - fa.y0) / (fa.y1 - fa.y0));
      let gg = g;
      if (aj.curvo === 'cone' && pc.apice) {   // setor plano enrolado num cone/tronco (cone de pipoca, saia de cupcake)
        gg = subdivide(g, 4); const [ax, ay] = pc.apice, ps = gg.attributes.position;
        const angs = p.plano.filter(([x, y]) => Math.hypot(x - ax, y - ay) > 1).map(([x, y]) => Math.atan2(y - ay, x - ax)).sort((a, b) => a - b);
        let gap = angs[0] + 2 * Math.PI - angs[angs.length - 1], ig = angs.length - 1; for (let q = 0; q < angs.length - 1; q++) if (angs[q + 1] - angs[q] > gap) { gap = angs[q + 1] - angs[q]; ig = q; }
        const tmin = angs[(ig + 1) % angs.length], tmax = tmin + 2 * Math.PI - gap;
        const ang = (x, y) => { let t = Math.atan2(y, x) - tmin; while (t < -1e-6) t += 2 * Math.PI; return t; };
        const sa = Math.min(.98, (tmax - tmin) / (2 * Math.PI) * (aj.fs || .95)), ca = Math.sqrt(1 - sa * sa);
        pc._cone = ([px, py]) => { const x = px - ax, y = py - ay, rr = Math.hypot(x, y), t = ang(x, y) / sa; return [rr * sa * Math.cos(t), rr * sa * Math.sin(t), -rr * ca]; };
        for (let i = 0; i < ps.count; i++) { const x = ps.getX(i) - ax, y = ps.getY(i) - ay, rr = Math.hypot(x, y), t = ang(x, y) / sa;
          ps.setXYZ(i, rr * sa * Math.cos(t), (aj.espelho ? -1 : 1) * rr * sa * Math.sin(t), -rr * ca); }
        gg.computeVertexNormals();
      } else if (aj.curvo === 'travesseiro' && p.papel === 'face') {   // caixa travesseiro: as duas faces estufam
        gg = subdivide(g, 4); const ps = gg.attributes.position; let a = [1e9, 1e9], b = [-1e9, -1e9];
        p.plano.forEach(([x, y]) => { a = [Math.min(a[0], x), Math.min(a[1], y)]; b = [Math.max(b[0], x), Math.max(b[1], y)]; });
        const h = aj.h || (b[1] - a[1]) * .3;
        for (let i = 0; i < ps.count; i++) { const u = (ps.getX(i) - a[0]) / (b[0] - a[0]), v = (ps.getY(i) - a[1]) / (b[1] - a[1]);
          ps.setZ(i, h * Math.sin(Math.PI * v) * Math.pow(Math.max(0, Math.sin(Math.PI * u)), .35)); }
        gg.applyMatrix4(mat4(p.M)); gg.computeVertexNormals();
      } else if (aj.curvo === 'travesseiro') { return; }
      else if (aj.grade) { gg = g; }
      else { gg.applyMatrix4(mat4(p.M)); }
      if (off) gg.applyMatrix4(off);
      const g2 = gg;
      if (aj.grade) {   // divisória: tiras em pé, cruzadas
        const n = aj.grade; let a = [1e9, 1e9], b = [-1e9, -1e9]; p.plano.forEach(([x, y]) => { a = [Math.min(a[0], x), Math.min(a[1], y)]; b = [Math.max(b[0], x), Math.max(b[1], y)]; });
        const longa = ip === 0, outra = pecas[1 - ip]; let oa = 1e9, ob = -1e9; (outra ? outra.paineis[0].plano : p.plano).forEach(([x]) => { oa = Math.min(oa, x); ob = Math.max(ob, x); });
        const Lo = ob - oa;
        for (let q = 1; q <= n; q++) { const c2 = g2.clone(), ps = c2.attributes.position, pos0 = Lo * q / (n + 1);
          for (let i = 0; i < ps.count; i++) { const x = ps.getX(i) - a[0], y = ps.getY(i) - a[1]; if (longa) ps.setXYZ(i, x, pos0, y); else ps.setXYZ(i, pos0, x, y); }
          c2.computeVertexNormals();
          const m1 = new THREE.Mesh(c2, frente), m2 = new THREE.Mesh(c2, verso); [m1, m2].forEach(m => { m.castShadow = m.receiveShadow = true; pg.add(m); }); meshes.push({ m1, m2, p, pc }); }
        return;
      }
      const m1 = new THREE.Mesh(g2, frente), m2 = new THREE.Mesh(g2, verso);
      [m1, m2].forEach(m => { m.castShadow = true; m.receiveShadow = true; m.userData = { papel: p.papel, id: p.id, peca: pc.id }; pg.add(m); });
      meshes.push({ m1, m2, p, pc });
    });
  });
  // eixo "para cima" do mundo e frente
  const pcP = pecas.find(p => p.arte.some(a => a.principal)) || pecas[0];
  const fP = pcP.arte.find(a => a.principal) || pcP.arte[0];
  let U = new THREE.Vector3(0, 0, -1), F = new THREE.Vector3(0, -1, 0);
  if (fP) { const pn = pcP.paineis.find(p => p.id === fP.painel); const R = mat4(pn.M); F = new THREE.Vector3(0, 0, 1).transformDirection(R); }
  if (Array.isArray(aj.up)) U = new THREE.Vector3(...aj.up).normalize();
  else if (aj.up === 'n') U = F.clone();
  else if (pcP.up3d) U = new THREE.Vector3(...pcP.up3d).normalize();
  if (aj.frente) { const pn = pcP.paineis.find(p => p.id === aj.frente); if (pn) F = new THREE.Vector3(0, 0, 1).transformDirection(mat4(pn.M)); if (aj.frenteNeg) F.negate(); }
  if (Math.abs(F.dot(U)) > .9 && pcP.up3d) F = new THREE.Vector3(...pcP.up3d).negate();   // topo com logo: câmera do lado em que o texto fica de pé
  if (Math.abs(F.dot(U)) > .9) { F = new THREE.Vector3(1, 0, 0); if (Math.abs(F.dot(U)) > .9) F = new THREE.Vector3(0, 1, 0); }
  if (Array.isArray(aj.F)) F = new THREE.Vector3(...aj.F);
  if (pcP._cone && fP) { const q = pcP._cone(centroide(fP.segura)); F = new THREE.Vector3(q[0], q[1], 0); }
  F.addScaledVector(U, -F.dot(U)).normalize(); const Sd = new THREE.Vector3().crossVectors(U, F).normalize();
  // várias peças: gira cada peça secundária (24 rotações de eixo) para o "para cima" da principal e encaixa (topo/centro/base)
  if (aj.montar) {
    const pr = pecas.find(p => p.id === aj.montar.principal) || pecas[0], gp = grupo.children[pecas.indexOf(pr)];
    const Um = U.clone();
    const bm = new THREE.Box3().setFromObject(gp), em = bm.getSize(new THREE.Vector3()), cm = bm.getCenter(new THREE.Vector3());
    const rots = []; const ax = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
    for (const pmt of [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]) for (const sx of [1, -1]) for (const sy of [1, -1]) for (const sz of [1, -1]) {
      const m = new THREE.Matrix4(); const r = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]; r[0][pmt[0]] = sx; r[1][pmt[1]] = sy; r[2][pmt[2]] = sz;
      m.set(r[0][0], r[0][1], r[0][2], 0, r[1][0], r[1][1], r[1][2], 0, r[2][0], r[2][1], r[2][2], 0, 0, 0, 0, 1); if (m.determinant() > 0) rots.push(m); }
    const grupos = grupo.children.slice();
    pecas.forEach((pc, i) => { const cfg = (aj.montar.outras || {})[pc.id] || (aj.montar.resto ? { modo: aj.montar.resto } : null); if (!cfg || pc === pr) return; const g = grupos[i];
      if (cfg.modo === 'esconder') { g.visible = false; grupo.remove(g); return; }
      const up = new THREE.Vector3(...cfg.up).normalize(); let best = null;
      rots.forEach(R => { if (up.clone().applyMatrix4(R).dot(Um) < .99) return; const gc = g.clone(true); gc.children.forEach(m => { m.geometry = m.geometry.clone().applyMatrix4(R); });
        const e = new THREE.Box3().setFromObject(gc).getSize(new THREE.Vector3()); const dU = Math.abs(Um.x) > .5 ? 'x' : Math.abs(Um.y) > .5 ? 'y' : 'z';
        let err = 0; ['x', 'y', 'z'].forEach(k => { if (k !== dU) err += Math.abs(e[k] - em[k]); }); if (!best || err < best.err) best = { R, err }; });
      if (!best) { console.error("sem rotacao", pc.id, JSON.stringify(up), JSON.stringify(Um)); return; } new Set(g.children.map(m => m.geometry)).forEach(q => q.applyMatrix4(best.R));
      const b = new THREE.Box3().setFromObject(g), cc = b.getCenter(new THREE.Vector3()), t = cm.clone().sub(cc);
      const topoM = Math.max(bm.min.dot(Um), bm.max.dot(Um)), baseM = Math.min(bm.min.dot(Um), bm.max.dot(Um));
      const topo = Math.max(b.min.dot(Um), b.max.dot(Um)), base = Math.min(b.min.dot(Um), b.max.dot(Um));
      const tU = t.dot(Um); t.addScaledVector(Um, -tU);
      if (cfg.modo === 'topo') t.addScaledVector(Um, topoM - topo + (cfg.folga || 0));
      else if (cfg.modo === 'base') t.addScaledVector(Um, baseM - base + (cfg.folga || 0));
      else t.addScaledVector(Um, tU);
      if (cfg.desloca) t.add(new THREE.Vector3(...cfg.desloca));
      const T = new THREE.Matrix4().makeTranslation(t.x, t.y, t.z); new Set(g.children.map(m => m.geometry)).forEach(q => q.applyMatrix4(T));
    });
  }
  for (let i = meshes.length - 1; i >= 0; i--) if (!meshes[i].m1.parent || !meshes[i].m1.parent.parent) meshes.splice(i, 1);
  // centro, raio
  const box = new THREE.Box3().setFromObject(grupo), c = box.getCenter(new THREE.Vector3()), r = box.getSize(new THREE.Vector3()).length() / 2;
  // painéis de dentro (abas, cola, reforço) recuam para o centro: a face de fora fica por cima
  const RANK = { face: 0, verso: 0, spine: 0, flap: 1, glue: 2 };
  meshes.forEach(({ m1, m2, p }) => { const rk = RANK[p.papel] == null ? 1.5 : RANK[p.papel]; if (!rk) return;
    [m1, m2].forEach(m => { const ps = m.geometry.attributes.position; if (m === m2) return;
      const nrm = aj.plano ? new THREE.Vector3(0, 0, 1).transformDirection(mat4(p.M)) : null;
      for (let i = 0; i < ps.count; i++) { const v = new THREE.Vector3(ps.getX(i), ps.getY(i), ps.getZ(i));
        if (nrm) v.addScaledVector(nrm, rk * .006 * r); else { const dd = c.clone().sub(v); const n = dd.length() || 1; v.addScaledVector(dd, rk * .004 * r / n); }
        ps.setXYZ(i, v.x, v.y, v.z); }
      ps.needsUpdate = true; m.geometry.computeBoundingSphere(); }); });
  const az = (aj.az != null ? aj.az : 38) * Math.PI / 180, el = (aj.el != null ? aj.el : 24) * Math.PI / 180;
  const D = F.clone().multiplyScalar(Math.cos(az)).addScaledVector(Sd, Math.sin(az)).multiplyScalar(Math.cos(el)).addScaledVector(U, Math.sin(el)).normalize();
  // chão + luzes no referencial da caixa
  let minU = 1e9; meshes.forEach(({ m1 }) => { const ps = m1.geometry.attributes.position; for (let i = 0; i < ps.count; i++) minU = Math.min(minU, new THREE.Vector3(ps.getX(i), ps.getY(i), ps.getZ(i)).dot(U)); });
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(r * 30, r * 30), new THREE.ShadowMaterial({ opacity: .22 }));
  chao.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), U); chao.position.copy(c).addScaledVector(U, minU - c.dot(U) - .3); chao.receiveShadow = true; scene.add(chao);
  // sombra de contato (macia) por baixo
  const cs = document.createElement('canvas'); cs.width = cs.height = 256; const cx = cs.getContext('2d'), gr = cx.createRadialGradient(128, 128, 10, 128, 128, 128);
  gr.addColorStop(0, 'rgba(0,0,0,.30)'); gr.addColorStop(.55, 'rgba(0,0,0,.10)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, 256, 256);
  const ct = new THREE.Mesh(new THREE.PlaneGeometry(r * 2.3, r * 2.3), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cs), transparent: true, depthWrite: false }));
  ct.quaternion.copy(chao.quaternion); ct.position.copy(chao.position).addScaledVector(U, .05); scene.add(ct);
  scene.add(new THREE.HemisphereLight(0xffffff, 0xd8d2c8, 1.45));
  const sol = new THREE.DirectionalLight(0xffffff, 1.9);
  sol.position.copy(c).addScaledVector(U, r * 6).addScaledVector(F, r * 1.6).addScaledVector(Sd, -r * 2.2); sol.target.position.copy(c); scene.add(sol, sol.target);
  sol.castShadow = true; sol.shadow.mapSize.set(4096, 4096); const sc = sol.shadow.camera; sc.left = sc.bottom = -r * 9; sc.right = sc.top = r * 9; sc.near = r * .5; sc.far = r * 20; sol.shadow.radius = 6; sol.shadow.bias = -0.0004; sol.shadow.normalBias = r * .004;
  const fill = new THREE.DirectionalLight(0xfff4e8, .55); fill.position.copy(c).addScaledVector(F, r * 3).addScaledVector(Sd, r * 3); scene.add(fill);
  // câmera e enquadramento
  const cam = new THREE.PerspectiveCamera(24, 1, r * .05, r * 40); cam.up.copy(U);
  const dist = r / Math.sin(12 * Math.PI / 180) * 1.02; let alvo = c.clone();
  for (let it = 0; it < 3; it++) {
    cam.position.copy(alvo).addScaledVector(D, dist); cam.lookAt(alvo); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
    let a = [1e9, 1e9], b = [-1e9, -1e9];
    meshes.forEach(({ m1 }) => { const ps = m1.geometry.attributes.position; for (let i = 0; i < ps.count; i++) { const v = new THREE.Vector3(ps.getX(i), ps.getY(i), ps.getZ(i)).project(cam); a = [Math.min(a[0], v.x), Math.min(a[1], v.y)]; b = [Math.max(b[0], v.x), Math.max(b[1], v.y)]; } });
    const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 + .03;
    const right = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 0), upc = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 1);
    const h = Math.tan(12 * Math.PI / 180) * dist / cam.zoom;
    alvo.addScaledVector(right, mx * h).addScaledVector(upc, my * h);
    cam.zoom *= (opts.preenche || .78) * 2 / Math.max(b[0] - a[0], b[1] - a[1]); cam.updateProjectionMatrix();
  }
  renderer.render(scene, cam);
  const url = renderer.domElement.toDataURL('image/webp', opts.q || .86);
  scene.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.material) { if (o.material.map) o.material.map.dispose(); o.material.dispose(); } });
  return { url, kit: { nome: k.nome, tema: k.tema } };
};
window.mtPronto = true;
