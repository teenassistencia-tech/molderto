/* MOLDERTO – gerador de facas no navegador (Pyodide). Roda em Web Worker para não travar a página. */
let py = null, pronto = null, carregados = new Set();
const LIBS = ['molderto.py', 'molderto_pecas.py', 'molderto_ondulado.py', 'molderto_prisma.py', 'molderto_rsc.py', 'molderto_inclinada.py', 'minipdf.py', 'web.py'];
const DIR = '/home/pyodide/molderto/';
let V = '';
// geradores que carregam outro gerador (spec_from_file_location)
const DEPS = { E0050_caixa_garrafa: ['E0005_fundo_automatico.py'] };

async function buscarPy(nome) {
  if (carregados.has(nome)) return;
  const r = await fetch('/py/' + nome + '?v=' + V);
  if (!r.ok) throw new Error('arquivo ' + nome + ' não encontrado');
  py.FS.writeFile(DIR + nome, await r.text());
  carregados.add(nome);
}

async function iniciar(base, versao) {
  V = versao;
  postMessage({ tipo: 'status', msg: 'Preparando o gerador… (na primeira vez baixa cerca de 15 MB; depois fica guardado no navegador)' });
  importScripts(base + 'pyodide.js');
  py = await loadPyodide({ indexURL: base });
  postMessage({ tipo: 'status', msg: 'Carregando geometria…' });
  await py.loadPackage(['numpy', 'shapely']);
  py.FS.mkdirTree(DIR);
  await Promise.all(LIBS.map(buscarPy));
  py.runPython(`import sys\nsys.path.insert(0, '${DIR}')\nimport web`);
  postMessage({ tipo: 'pronto' });
}

onmessage = async (ev) => {
  const m = ev.data;
  try {
    if (m.tipo === 'iniciar') {
      if (!pronto) pronto = iniciar(m.base, m.versao);
      await pronto;
      return;
    }
    if (m.tipo === 'gerar') {
      await pronto;
      await Promise.all((DEPS[m.mod] || []).map(buscarPy));
      await buscarPy(m.mod + '.py');
      const web = py.pyimport('web');
      const t = (m.t === null || m.t === '' || m.t === undefined) ? null : Number(m.t);
      const r = web.gerar.callKwargs(m.mod, Number(m.C), Number(m.L), Number(m.A), t, { var: JSON.stringify(m.var || {}), marca: true });
      web.destroy();
      const out = r.toJs({ dict_converter: Object.fromEntries });
      r.destroy();
      const pdf = out.pdf instanceof Uint8Array ? out.pdf : new Uint8Array(out.pdf);
      postMessage({ tipo: 'faca', id: m.id, svg: out.svg, pdf, legenda: out.legenda, montagem: out.montagem, nome: out.nome, t: out.t, material: out.material, p3d: out.p3d, v3d: out.v3d }, [pdf.buffer]);
    }
  } catch (e) {
    let msg = String(e && e.message || e);
    const am = msg.match(/AssertionError: (.+)/);
    const ve = msg.match(/(ValueError|ZeroDivisionError|TypeError): (.+)/);
    if (am) msg = am[1].trim();
    else if (ve) msg = 'Medida ou variação inválida (' + ve[2].trim().slice(0, 120) + ').';
    else if (msg.length > 300) msg = msg.slice(-300);
    postMessage({ tipo: 'erro', id: m.id, msg });
  }
};
