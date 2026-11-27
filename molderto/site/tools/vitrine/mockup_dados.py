# -*- coding: utf-8 -*-
"""MOLDERTO – vitrine: extrai a caixa MONTADA (painéis 3D já dobrados + faces de arte) de cada modelo/estrutura.
Uso: python mockup_dados.py <pasta py/> <catalogo.json> <saida_dir> [ids...]
Gera <saida_dir>/<ID>.json  (ID = MD-0001 ou E0002) com:
  pecas: [{id, paineis:[{id, papel, plano:[[x,y]...], M:[16], pai}], arte:[{painel, para_cima, principal, lado, segura}],
           so_cor:[ids], sem_arte:[{poly,tipo}], furos:[[...]], cola:[[...]], up3d, bbox}]"""
import sys, os, json, importlib, math, traceback
PY, CAT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, PY)
os.environ.setdefault('MOLDERTO_SEM_GRID', '1')
import numpy as np
import molderto as M

R = lambda v: round(float(v), 2)


def dados(mod, C, L, A, var):
    m = importlib.import_module(mod)
    st = m.build(float(C), float(L), float(A), **{k: str(v) for k, v in (var or {}).items()})
    st.layout()
    out = []
    for pc in st.pieces:
        f3 = pc.fold3d()
        ps = []
        for p in pc.panels.values():
            T = f3[p.id][0]
            ps.append({'id': p.id, 'papel': p.role, 'pai': p.parent, 'plano': [[R(x), R(y)] for x, y in p.pts],
                       'M': [round(float(v), 5) for v in T.flatten()]})
        try:
            af = M._art_faces(pc)
        except Exception:
            af = []
        arte = [{'painel': a['painel'], 'para_cima': a['para_cima'], 'principal': a['principal_logo'], 'lado': a['lado'],
                 'segura': [[R(x), R(y)] for x, y in a['area_segura']]} for a in af]
        up = None
        for a in pc.art:
            if a.get('principal') and a.get('up3d') is not None: up = list(map(float, a['up3d']))
        if up is None:
            for a in pc.art:
                if a.get('up3d') is not None: up = list(map(float, a['up3d'])); break
        out.append({'id': pc.id, 'paineis': ps, 'arte': arte, 'so_cor': list(pc.so_cor), 'up3d': up,
                    'sem_arte': [{'poly': [[R(x), R(y)] for x, y in n['poly']], 'tipo': n.get('tipo', 'proibido')} for n in pc.no_art],
                    'furos': [[[R(x), R(y)] for x, y in c['pts']] for c in pc.extra_cuts if c.get('closed') and len(c['pts']) > 2],
                    'cola': [[[R(x), R(y)] for x, y in g['poly']] for g in pc.glue if g.get('poly')],
                    'bbox': [R(v) for v in pc.box['bbox']] if pc.box else None})
    if mod[:5] in ('E0043', 'E0047'):
        for pc in out:
            pts = max(pc['paineis'], key=lambda p: len(p['plano']))['plano']
            pc['apice'] = _apice(pts)
    return {'pecas': out, 't': st.t}


def _apice(pts):
    """centro comum dos arcos do setor (cone/saia): moda dos circuncentros de trios de vertices proximos"""
    P = np.array(pts, float); n = len(P); cs = []
    for i in range(n):
        a, b, c = P[i], P[(i + 2) % n], P[(i + 4) % n]
        d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
        if abs(d) < 1e-6: continue
        ux = ((a @ a) * (b[1] - c[1]) + (b @ b) * (c[1] - a[1]) + (c @ c) * (a[1] - b[1])) / d
        uy = ((a @ a) * (c[0] - b[0]) + (b @ b) * (a[0] - c[0]) + (c @ c) * (b[0] - a[0])) / d
        if abs(ux) < 1e4 and abs(uy) < 1e4: cs.append((ux, uy))
    cs = np.array(cs); best = None
    for q in cs:
        k = int((np.hypot(*(cs - q).T) < 1.0).sum())
        if best is None or k > best[0]: best = (k, q)
    m = cs[np.hypot(*(cs - best[1]).T) < 1.0].mean(axis=0)
    return [R(m[0]), R(m[1])]


def main():
    cat = json.load(open(CAT, encoding='utf-8'))
    est = {e['c']: e for e in cat['estruturas']}
    ids = sys.argv[4:]
    itens = []
    for e in cat['estruturas']:
        C, L, A = e['sizes'][min(1, len(e['sizes']) - 1)]
        itens.append((e['c'], e['mod'], C, L, A, {v['k']: v['def'] for v in e['vars'] if v.get('def') not in (None, '')}, e['cat'], e['pt']))
    for md in cat['modelos']:
        e = est[md['e']]
        var = {v['k']: v['def'] for v in e['vars'] if v.get('def') not in (None, '')}
        var.update(md.get('v') or {})
        itens.append((md['id'], e['mod'], md['C'], md['L'], md['A'], var, md['cat'], md['pt']))
    if ids: itens = [i for i in itens if i[0] in ids or (i[0].startswith('E') and 'E*' in ids) or (i[0].startswith('MD') and 'MD*' in ids)]
    os.makedirs(OUT, exist_ok=True)
    ok = er = 0
    for (i, mod, C, L, A, var, catg, nome) in itens:
        fn = os.path.join(OUT, i + '.json')
        try:
            d = dados(mod, C, L, A, var)
            d.update({'id': i, 'mod': mod, 'C': C, 'L': L, 'A': A, 'cat': catg, 'nome': nome, 'e': mod[:5]})
            json.dump(d, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            ok += 1
        except Exception as ex:
            er += 1; print('ERRO', i, mod, repr(ex)[:200])
    print('ok', ok, 'erros', er)


if __name__ == '__main__':
    main()
