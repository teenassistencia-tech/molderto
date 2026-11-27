/* MOLDERTO – prévia 3D simples: dobra os painéis da faca (mesma convenção do gerador: eixo p1->p2, regra da mão direita,
   ângulo positivo dobra para longe de quem olha) e desenha num <canvas>, sem bibliotecas. Arrastar = girar. */
window.MtPrevia3D = function (canvas, slider, onFrac) {
  const ctx = canvas.getContext('2d');
  let pecas = [], frac = 1, yaw = -0.6, pitch = -1.0, anim = null, dpr = 1;
  const mul = (A, B) => { const C = new Array(12); for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) C[i * 4 + j] = A[i * 4] * B[j] + A[i * 4 + 1] * B[4 + j] + A[i * 4 + 2] * B[8 + j] + (j === 3 ? A[i * 4 + 3] : 0); return C; };
  const I = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];
  function rot(p1, p2, a) {
    let x = p2[0] - p1[0], y = p2[1] - p1[1]; const n = Math.hypot(x, y) || 1; x /= n; y /= n;
    const c = Math.cos(a), s = Math.sin(a), z = 0;
    const R = [c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s,
               y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s,
               z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)];
    const ox = p1[0], oy = p1[1];
    return [R[0], R[1], R[2], ox - (R[0] * ox + R[1] * oy), R[3], R[4], R[5], oy - (R[3] * ox + R[4] * oy), R[6], R[7], R[8], -(R[6] * ox + R[7] * oy)];
  }
  function dobra(f) {
    const faces = [];
    pecas.forEach(pc => {
      const T = {}, pend = pc.paineis.slice(); let guard = 0;
      while (pend.length && guard++ < 500) for (let i = pend.length - 1; i >= 0; i--) {
        const p = pend[i];
        if (p.pai == null || T[p.pai]) {
          T[p.id] = p.pai == null || !p.eixo ? (T[p.pai] || I) : mul(T[p.pai], rot(p.eixo[0], p.eixo[1], p.ang * f * Math.PI / 180));
          pend.splice(i, 1);
        }
      }
      pc.paineis.forEach(p => {
        const M = T[p.id]; if (!M) return;
        const pts = p.pts.map(([x, y]) => [M[0] * x + M[1] * y + M[3], M[4] * x + M[5] * y + M[7], M[8] * x + M[9] * y + M[11]]);
        faces.push({ pts, n: [M[2], M[6], M[10]], papel: p.papel });
      });
    });
    return faces;
  }
  function fitRaio(faces) {
    let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9];
    faces.forEach(f => f.pts.forEach(p => { for (let k = 0; k < 3; k++) { mn[k] = Math.min(mn[k], p[k]); mx[k] = Math.max(mx[k], p[k]); } }));
    const c = mn.map((v, k) => (v + mx[k]) / 2);
    return { c, r: Math.max(1, Math.hypot(mx[0] - mn[0], mx[1] - mn[1], mx[2] - mn[2]) / 2) };
  }
  function desenha() {
    const W = canvas.clientWidth, H = canvas.clientHeight; if (!W || !H) return;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    if (canvas.width !== Math.round(W * dpr)) { canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    if (!pecas.length) return;
    const faces = dobra(frac), { c, r } = fitRaio(faces);
    // painéis que ficam por dentro (abas, cola, reforços) recuam um pouco para o centro: a face externa fica por cima
    const RANK = { face: 0, flap: 1, verso: 0, spine: 0 };
    faces.forEach(f => { const k = (RANK[f.papel] == null ? 2 : RANK[f.papel]) * 0.006 * r * frac; if (!k) return;
      f.pts = f.pts.map(p => { const d = [c[0] - p[0], c[1] - p[1], c[2] - p[2]], n = Math.hypot(...d) || 1; return [p[0] + d[0] / n * k, p[1] + d[1] / n * k, p[2] + d[2] / n * k]; }); });
    const s = Math.min(W, H) * 0.42 / r;
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    const cam = p => { const x = p[0] - c[0], y = p[1] - c[1], z = p[2] - c[2];
      const x1 = cy * x - sy * y, y1 = sy * x + cy * y; return [x1, cp * y1 - sp * z, sp * y1 + cp * z]; };
    const camN = n => { const x1 = cy * n[0] - sy * n[1], y1 = sy * n[0] + cy * n[1]; return [x1, cp * y1 - sp * n[2], sp * y1 + cp * n[2]]; };
    const D = r * 4;
    const proj = q => { const k = D / (D - q[2]); return [W / 2 + q[0] * s * k, H / 2 - q[1] * s * k]; };
    const L = [0.35, 0.55, 0.76];
    faces.forEach(f => { f.q = f.pts.map(cam); f.z = f.q.reduce((a, q) => a + q[2], 0) / f.q.length; f.nc = camN(f.n);
      f.rk = RANK[f.papel] == null ? 2 : RANK[f.papel]; f.d = f.n[0] * f.pts[0][0] + f.n[1] * f.pts[0][1] + f.n[2] * f.pts[0][2]; });
    // painéis no mesmo plano (parede + reforço/aba encostada): mesma profundidade, o de dentro desenha primeiro
    const g = faces.map((_, i) => i), raiz = i => g[i] === i ? i : (g[i] = raiz(g[i]));
    for (let i = 0; i < faces.length; i++) for (let j = i + 1; j < faces.length; j++) {
      const A = faces[i], B = faces[j], dot = A.n[0] * B.n[0] + A.n[1] * B.n[1] + A.n[2] * B.n[2];
      if (Math.abs(dot) > 0.995 && Math.abs(A.d - Math.sign(dot) * B.d) < 0.03 * r) g[raiz(i)] = raiz(j);
    }
    const soma = {}, cont = {};
    faces.forEach((f, i) => { const k = raiz(i); soma[k] = (soma[k] || 0) + f.z; cont[k] = (cont[k] || 0) + 1; });
    faces.forEach((f, i) => { const k = raiz(i); f.gz = soma[k] / cont[k]; const m = [0, 1, 2].map(k => f.pts.reduce((a, p) => a + p[k], 0) / f.pts.length - c[k]);
      const sd = m[0] * f.n[0] + m[1] * f.n[1] + m[2] * f.n[2], o = camN(f.n.map(v => v * (sd >= 0 ? 1 : -1)));
      f.fr = o[2] >= 0 ? 1 : -1; });   // câmera do lado de fora deste plano? então o painel de dentro vai primeiro
    faces.sort((a, b) => (a.gz - b.gz) || (a.fr * (b.rk - a.rk)) || (a.z - b.z));
    ctx.lineJoin = 'round';
    faces.forEach(f => {
      const fora = f.nc[2] >= 0;                         // lado impresso virado para quem olha
      const luz = 0.62 + 0.38 * Math.abs(f.nc[0] * L[0] + f.nc[1] * L[1] + f.nc[2] * L[2]);
      const base = f.papel === 'glue' ? [191, 230, 200] : fora ? [250, 250, 247] : [214, 190, 150];
      ctx.fillStyle = `rgb(${base.map(v => Math.round(v * luz)).join(',')})`;
      ctx.beginPath(); f.q.forEach((q, i) => { const [x, y] = proj(q); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.closePath();
      ctx.fill(); ctx.strokeStyle = 'rgba(40,40,48,.55)'; ctx.lineWidth = 1; ctx.stroke();
    });
  }
  function anima(ate, ms) {
    cancelAnimationFrame(anim); const de = frac, t0 = performance.now();
    const passo = t => { const k = Math.min(1, (t - t0) / ms), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      frac = de + (ate - de) * e; if (slider) slider.value = Math.round(frac * 100); desenha(); if (k < 1) anim = requestAnimationFrame(passo); };
    anim = requestAnimationFrame(passo);
  }
  // girar com o dedo/mouse
  let arr = null;
  canvas.addEventListener('pointerdown', e => { canvas.setPointerCapture(e.pointerId); arr = [e.clientX, e.clientY]; });
  canvas.addEventListener('pointermove', e => { if (!arr) return; yaw += (e.clientX - arr[0]) * 0.01; pitch = Math.max(-3.1, Math.min(0.2, pitch + (e.clientY - arr[1]) * 0.01)); arr = [e.clientX, e.clientY]; desenha(); });
  const solta = () => { arr = null; }; canvas.addEventListener('pointerup', solta); canvas.addEventListener('pointercancel', solta);
  if (slider) slider.addEventListener('input', () => { cancelAnimationFrame(anim); frac = slider.value / 100; desenha(); });
  window.addEventListener('resize', desenha);
  return {
    dados(json) { try { pecas = typeof json === 'string' ? JSON.parse(json) : (json || []); } catch (e) { pecas = []; } desenha(); },
    mostrar() { frac = 0; if (slider) slider.value = 0; desenha(); anima(1, 1600); },
    desenha
  };
};
