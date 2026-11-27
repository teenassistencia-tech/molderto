const { loadPyodide } = require('pyodide');
const fs = require('fs');
const SITE = '/home/claude/molderto/site';
const cat = JSON.parse(fs.readFileSync(SITE + '/catalogo.json'));
const E = Object.fromEntries(cat.estruturas.map(e => [e.c, e]));
let jobs = []; const OUTJ = {};
cat.estruturas.forEach(e => e.sizes.forEach(s => jobs.push({ id: e.c + ' ' + s.join('x'), mod: e.mod, C: s[0], L: s[1], A: s[2], v: {} })));
cat.estruturas.forEach(e => e.vars.forEach(v => v.ops.forEach(o => jobs.push({ id: e.c + ' ' + v.k + '=' + o, mod: e.mod, C: e.sizes[1][0], L: e.sizes[1][1], A: e.sizes[1][2], v: { [v.k]: o } }))));
cat.modelos.forEach(m => jobs.push({ id: m.id, mod: E[m.e].mod, C: m.C, L: m.L, A: m.A, v: m.v }));
if (process.argv[2]) jobs = jobs.filter(j => j.id.startsWith(process.argv[2]));
async function nova() {
  const py = await loadPyodide({ indexURL: '/tmp/pyo/pyodide/' });
  await py.loadPackage(['numpy', 'shapely'], { messageCallback: () => {} });
  py.FS.mkdirTree('/m');
  for (const f of fs.readdirSync(SITE + '/py').filter(f => f.endsWith('.py'))) py.FS.writeFile('/m/' + f, fs.readFileSync(SITE + '/py/' + f, 'utf8'));
  py.runPython("import sys; sys.path.insert(0,'/m'); import web, json");
  return py;
}
(async () => {
  let py = await nova(), ok = 0, fal = [];
  for (const j of jobs) {
    try {
      py.globals.set('J', JSON.stringify(j));
      py.runPython("j=json.loads(J); r=web.gerar(j['mod'], j['C'], j['L'], j['A'], None, json.dumps(j['v']), marca=False)");
      OUTJ[j.mod + ' ' + j.C + ' ' + j.L + ' ' + j.A + ' ' + py.runPython("json.dumps(json.loads(j['v'] if isinstance(j['v'],str) else json.dumps(j['v'])), sort_keys=True)")] = py.runPython("r['svg']");
      ok++;
    } catch (e) {
      const msg = String(e.message || e);
      const fatal = /fatal|CppException|TopologyException/.test(msg);
      const am = msg.match(/AssertionError: (.+)/);
      fal.push(j.id + ' :: ' + (fatal ? 'FATAL ' : '') + (am ? am[1] : msg.split('\n').filter(Boolean).slice(-1)[0]).slice(0, 160));
      if (fatal) py = await nova();
    }
  }
  fs.writeFileSync('/tmp/p.json', JSON.stringify(OUTJ)); console.log('ok', ok, 'falhas', fal.length); fal.forEach(f => console.log(f));
})();
