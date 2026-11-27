/* MOLDERTO – Caixa 3D da página do modelo: a MESMA montagem da foto da vitrine (tools/vitrine/render.js = assets/caixa3d-core.js),
   com a arte ilustrativa, furos/visor de verdade e a caixa na posição de uso. Arrastar = girar, roda/pinça = zoom. */
import { montar, novoRenderer } from '/assets/caixa3d-core.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

let EREF = null;
const erefP = fetch('/assets/eref3d.json?v=' + (window.MOLDERTO || {}).VERSAO).then(r => r.json()).then(j => (EREF = j)).catch(() => (EREF = {}));

window.MtCaixa3D = function (canvas) {
  const R = novoRenderer(canvas);
  let m = null, ctl = null, raf = 0, ocupado = false, pend = null, visivel = false, mexeu = 0;
  function tam() {
    const w = canvas.clientWidth || 600, h = canvas.clientHeight || 400;
    R.setPixelRatio(Math.min(2, window.devicePixelRatio || 1)); R.setSize(w, h, false);
    if (m) { m.cam.aspect = w / h; if (w < h) m.cam.zoom = m.zoom0 * w / h; else m.cam.zoom = m.zoom0; m.cam.updateProjectionMatrix(); }
  }
  function loop() {
    raf = requestAnimationFrame(loop);
    if (!visivel || !m) return;
    if (ctl) ctl.update();
    R.render(m.scene, m.cam);
  }
  new ResizeObserver(tam).observe(canvas);
  async function dados(d) {
    if (ocupado) { pend = d; return; }
    ocupado = true;
    try {
      await erefP; if (!d.Eref && EREF[d.e]) d.Eref = EREF[d.e];
      const n = await montar(d, { size: 800 });
      if (m) m.dispose();
      m = n; m.zoom0 = m.cam.zoom; tam();
      if (ctl) ctl.dispose();
      ctl = new OrbitControls(m.cam, canvas); ctl.target.copy(m.alvo); ctl.enableDamping = true; ctl.dampingFactor = .12; ctl.enablePan = false;
      ctl.rotateSpeed = .8; ctl.minDistance = m.cam.position.distanceTo(m.alvo) * .45; ctl.maxDistance = m.cam.position.distanceTo(m.alvo) * 2.2;
      ctl.addEventListener('start', () => { mexeu = 1; canvas.classList.add('girando'); });
      ctl.autoRotate = !mexeu; ctl.autoRotateSpeed = .6;
      setTimeout(() => { if (ctl) ctl.autoRotate = false; }, 4500);
      ctl.update();
      if (!raf) loop();
    } catch (e) { console.error('3D', e); }
    finally { ocupado = false; if (pend) { const p = pend; pend = null; dados(p); } }
  }
  return { dados, mostrar(v) { visivel = v !== false; if (visivel) tam(); }, pronto: () => !!m };
};
window.dispatchEvent(new Event('mtcaixa3d'));
