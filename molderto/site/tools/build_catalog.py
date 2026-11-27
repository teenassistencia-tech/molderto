# Gera site/catalogo.json e site/thumbs/E00NN.svg a partir de CATALOGO.csv / MODELOS.csv e dos geradores.
import csv, json, sys, os, re, glob, importlib, inspect, unicodedata
SRC = sys.argv[1]; SITE = sys.argv[2]
sys.path.insert(0, os.path.join(SITE, 'py')); sys.modules['reportlab'] = None
import molderto as M

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

cat = list(csv.DictReader(open(os.path.join(SRC, 'CATALOGO.csv'), encoding='utf-8-sig'), delimiter=';'))
mods = {os.path.basename(f)[:5]: os.path.basename(f)[:-3] for f in glob.glob(os.path.join(SITE, 'py', 'E00*.py')) if 'v1_original' not in f}
est = []
os.makedirs(os.path.join(SITE, 'thumbs'), exist_ok=True)
for r in cat:
    c = r['codigo']
    if c not in mods or r['status'] != 'aprovado': continue
    m = importlib.import_module(mods[c]); sig = inspect.signature(m.build)
    defaults = {k: v.default for k, v in list(sig.parameters.items())[3:]}
    vars_ = []
    vtxt = r['variacoes'].strip()
    if vtxt and vtxt not in ('—', '-'):
        for part in vtxt.split(';'):
            k, opts = part.strip().split('=', 1)
            ops = [o.strip() for o in opts.split('|')]
            fixed = [o for o in ops if not re.search(r'(^|\s)(mm|NxM)$|graus', o)]
            free = [o for o in ops if re.search(r'(^|\s)(mm|NxM)$|graus', o)]
            notas = {re.sub(r'\s*\(.*\)$', '', o): re.search(r'\((.*)\)$', o).group(1) for o in fixed if re.search(r'\((.*)\)$', o)}
            fixed = [re.sub(r'\s*\(.*\)$', '', o) for o in fixed]
            vars_.append({'k': k.strip(), 'notas': notas, 'ops': fixed, 'livre': free[0] if free else None, 'def': str(defaults.get(k.strip(), fixed[0]))})
    rot = {'C': 'Compr. (C)', 'L': 'Largura (L)', 'A': 'Altura (A)'}
    for p in r['parametros'].split(';'):
        p = p.strip(); mm_ = re.match(r'^([CLA])\s*\((.+)\)$', p)
        if mm_: rot[mm_.group(1)] = '%s (%s)' % ({'C': 'C', 'L': 'L', 'A': 'A'}[mm_.group(1)], mm_.group(2).replace('>=', '≥').replace('<=', '≤'))
    sizes = [list(s) for s in m.SIZES]
    # thumb: so corte + vinco, numeros curtos
    st = m.build(*sizes[1]); st.layout(); M.export_svg(st, '/tmp/_t.svg', 'x')
    svg = open('/tmp/_t.svg', encoding='utf-8').read()
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    keep = [re.search(r'<g id="vinco".*?</g>', svg, re.S).group(0), re.search(r'<g id="corte".*?</g>', svg, re.S).group(0)]
    body = '\n'.join(keep)
    body = re.sub(r'(\d+\.\d)\d+', r'\1', body); body = re.sub(r' id="[^"]+"', '', body); body = re.sub(r' inkscape:\w+="[^"]*"', '', body)
    W = float(vb.split()[2]); sw = max(0.6, W / 260)
    body = body.replace('stroke-width="0.2"', 'stroke-width="%.2f"' % sw).replace('stroke-dasharray="2 1"', 'stroke-dasharray="%.1f %.1f"' % (sw * 4, sw * 2.5))
    open(os.path.join(SITE, 'thumbs', c + '.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s">%s</svg>' % (vb, body))
    tdef = defaults.get('t')
    est.append({'c': c, 'mod': mods[c], 'pt': r['nome_pt'], 'en': r['nome_en'], 'cat': r['categoria'], 'norma': r['norma'],
                't': tdef, 'vars': vars_, 'rot': rot, 'sizes': sizes, 'semL': c == 'E0024' or all(s[1] == 0 for s in sizes), 'LigualC': c in ('E0031', 'E0033', 'E0034') or bool(re.search(r'L\s*=\s*C', r['parametros'])),
                'material': st.material, 's': slug(r['nome_pt'])})
codes = {e['c'] for e in est}
mods_ = []
def fnum(x):
    f = float(str(x).replace(',', '.')); return int(f) if f == int(f) else f
def _ler_modelos():
    rows = list(csv.reader(open(os.path.join(SRC, 'MODELOS.csv'), encoding='utf-8-sig'), delimiter=';'))
    h = rows[0]; n = len(h)
    for x in rows[1:]:
        if not x: continue
        if len(x) > n:  # variacao com ';' dentro (ex.: MD-0916) -> junta de volta
            k = len(x) - n; x = x[:2] + [','.join(x[2:3 + k])] + x[3 + k:]
        yield dict(zip(h, x))
for r in _ler_modelos():
    if r['estrutura'] not in codes: continue
    v = {}
    if r['variacao'].strip() not in ('padrão', 'padrao', ''):
        for kv in re.split(r'[,;]', r['variacao']):
            if '=' in kv: k, val = kv.split('=', 1); v[k.strip()] = val.strip()
    mods_.append({'id': r['codigo_modelo'], 'e': r['estrutura'], 'pt': r['nome_pt'], 'en': r['nome_en'], 'cat': r['categoria'],
                  'C': fnum(r['C']), 'L': fnum(r['L']), 'A': fnum(r['A']), 'mat': r['material_sugerido'], 'v': v, 's': slug(r['nome_pt'])})
cats = []
for e in est:
    if e['cat'] not in cats: cats.append(e['cat'])
json.dump({'estruturas': est, 'modelos': mods_, 'categorias': cats}, open(os.path.join(SITE, 'catalogo.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(est), 'estruturas', len(mods_), 'modelos', cats)
