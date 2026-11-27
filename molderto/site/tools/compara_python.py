import sys, json, re, hashlib
sys.modules['reportlab'] = None
sys.path.insert(0, '/home/claude/molderto/site/py')
import web
d = json.load(open('/home/claude/molderto/site/catalogo.json')); E = {e['c']: e for e in d['estruturas']}
jobs = [(e['mod'], *s, {}) for e in d['estruturas'] for s in e['sizes']] + [(E[m['e']]['mod'], m['C'], m['L'], m['A'], m['v']) for m in d['modelos']]
out = {}
for j in jobs:
    k = '%s %g %g %g %s' % (j[0], j[1], j[2], j[3], json.dumps(j[4], sort_keys=True))
    try:
        r = web.gerar(j[0], j[1], j[2], j[3], var=j[4], marca=False)
        out[k] = r['svg']
    except Exception as ex: out[k] = 'ERR ' + repr(ex)[:80]
json.dump(out, open(sys.argv[1], 'w'))
