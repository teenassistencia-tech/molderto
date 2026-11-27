# -*- coding: utf-8 -*-
"""Molderto - ponte entre o site (navegador, Pyodide) e os geradores Python.
gerar(modulo, C, L, A, t, var, marca) -> dict com svg, pdf (bytes), legenda, json resumido.
O SVG sai de molderto.export_svg e o PDF de molderto.export_pdf (as mesmas funcoes do computador);
no navegador o reportlab e trocado pelo minipdf (mesmos comandos de desenho, CMYK, 1:1)."""
import sys, types, importlib, math, json

try:
    import reportlab  # noqa: F401  (no computador usa o reportlab de verdade)
    _REAL_RL = True
except Exception:
    _REAL_RL = False
    import minipdf
    rl = types.ModuleType('reportlab'); lib = types.ModuleType('reportlab.lib'); pdfgen = types.ModuleType('reportlab.pdfgen')
    units = types.ModuleType('reportlab.lib.units'); units.mm = minipdf.mm
    colors = types.ModuleType('reportlab.lib.colors'); colors.CMYKColor = minipdf.CMYKColor
    canvas = types.ModuleType('reportlab.pdfgen.canvas'); canvas.Canvas = minipdf.Canvas
    for k, v in {'reportlab': rl, 'reportlab.lib': lib, 'reportlab.pdfgen': pdfgen, 'reportlab.lib.units': units,
                 'reportlab.lib.colors': colors, 'reportlab.pdfgen.canvas': canvas}.items():
        sys.modules[k] = v
    rl.lib = lib; rl.pdfgen = pdfgen; lib.units = units; lib.colors = colors; pdfgen.canvas = canvas



def _geometria_robusta(G=1e-6):
    """O GEOS do Pyodide nao consegue capturar a excecao interna de topologia (vira erro fatal).
    Com grid_size o GEOS usa o noder de snap-rounding, que e robusto e nao lanca essa excecao.
    Arredonda os cruzamentos a 0,000001 mm (invisivel: os arquivos usam 4 casas)."""
    import shapely
    from shapely.geometry.base import BaseGeometry
    for nome in ('intersection', 'union', 'difference', 'symmetric_difference'):
        f = getattr(shapely, nome)
        def met(self, other, grid_size=None, _f=f):
            return _f(self, other, grid_size=G if grid_size is None else grid_size)
        setattr(BaseGeometry, nome, met)
    ua = shapely.union_all
    def union_all(geoms, grid_size=None, axis=None, **kw):
        return ua(geoms, grid_size=G if grid_size is None else grid_size, axis=axis, **kw)
    shapely.union_all = union_all
    import shapely.ops
    shapely.ops.unary_union = lambda geoms: union_all(geoms, axis=None)
    # GEOS do Pyodide lanca excecao (fatal) em distance com geometria vazia; no PC devolve nan.
    _dist = BaseGeometry.distance
    def distance(self, other):
        if self.is_empty or other.is_empty: return float('nan')
        return _dist(self, other)
    BaseGeometry.distance = distance
    # GEOS 3.12 do Pyodide: buffer negativo de poligono com ponta estreita (ex.: fundo da E0053) volta VAZIO.
    # No PC (GEOS 3.14) da certo. Se vier vazio, refaz em 2, 3, 4... passos (mesmo resultado para juncao em mitra).
    import math as _m
    _buf = BaseGeometry.buffer
    def buffer(self, distance, *a, **kw):
        r = _buf(self, distance, *a, **kw)
        if distance < -1.0 and r.is_empty and not self.is_empty and self.area > 0:
            for n in (2, 3, 4, 5, 6, 8):
                g = self
                for _ in range(n):
                    g = _buf(g, distance / n, *a, **kw)
                    if g.is_empty: break
                if not g.is_empty: r = g; break
        return r
    BaseGeometry.buffer = buffer


import os
if os.environ.get('MOLDERTO_SEM_GRID') != '1': _geometria_robusta()
import molderto as M

MARCA = 'molderto.com – versão gratuita'
if not _REAL_RL:
    M._add_layers = lambda path, names: None
    _orig_save = minipdf.Canvas.save

    def _save_com_marca(self):
        if getattr(M, '_marca_ativa', False):
            self._code.append('/OC /Marca BDC')
            self.layers = self.layers + ['Marca']
            self.setFillColor(minipdf.CMYKColor(0, 0, 0, 0.6)); self.setAlpha(0.25)
            self.setFont('Helvetica-Bold', 18)
            step_x, step_y = 150 * minipdf.mm, 62 * minipdf.mm
            ny = int(self.H / step_y / 2) + 2; nx = int(self.W / step_x / 2) + 2
            for j in range(-ny, ny + 1):
                for i in range(-nx, nx + 1):
                    self.saveState(); self.translate(self.W / 2 + i * step_x + (j % 2) * step_x / 2, self.H / 2 + j * step_y); self.rotate(30)
                    self.drawCentredString(0, 0, MARCA); self.restoreState()
            self._code.append('EMC')
        _orig_save(self)
    minipdf.Canvas.save = _save_com_marca


def _marca_svg(svg):
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    W, H = float(m.group(1)), float(m.group(2))
    o = ['<g id="marca-dagua" inkscape:groupmode="layer" inkscape:label="Marca d\'agua" fill="#555555" fill-opacity="0.25" font-family="Helvetica,Arial,sans-serif" font-weight="bold" font-size="6.35" text-anchor="middle">']
    sx, sy = 150.0, 62.0
    ny = int(H / sy / 2) + 2; nx = int(W / sx / 2) + 2
    for j in range(-ny, ny + 1):
        for i in range(-nx, nx + 1):
            x = W / 2 + i * sx + (j % 2) * sx / 2; y = H / 2 - j * sy
            if -sx < x < W + sx and -sy < y < H + sy:
                o.append('<text transform="translate(%.2f %.2f) rotate(-30)">%s</text>' % (x, y, MARCA))
    o.append('</g>')
    return svg.replace('</svg>', '\n'.join(o) + '</svg>')


def _p3d(st):
    """Paineis e dobras (mesma convencao de Piece.fold3d) para a previa 3D do site."""
    out = []
    for pc in st.pieces:
        ps = []
        for p in pc.panels.values():
            ps.append({'id': p.id, 'pts': [[round(x, 2), round(y, 2)] for x, y in p.pts], 'pai': p.parent,
                       'eixo': [[round(a, 4), round(b, 4)] for a, b in p.axis] if p.axis else None, 'ang': p.angle, 'papel': p.role})
        out.append({'id': pc.id, 'paineis': ps})
    return out


def _vit(st, modulo=''):
    """Caixa montada para o 3D do site (mesmo formato de tools/vitrine/mockup_dados.py): paineis com matriz da dobra,
    faces de arte (para_cima, principal, area segura), furos/visor/alcas (cortes internos fechados), cola."""
    R = lambda v: round(float(v), 2)
    out = []
    for pc in st.pieces:
        f3 = pc.fold3d()
        ps = [{'id': p.id, 'papel': p.role, 'pai': p.parent, 'plano': [[R(x), R(y)] for x, y in p.pts],
               'M': [round(float(v), 5) for v in f3[p.id][0].flatten()]} for p in pc.panels.values()]
        try: af = M._art_faces(pc)
        except Exception: af = []
        arte = [{'painel': a['painel'], 'para_cima': a['para_cima'], 'principal': a['principal_logo'], 'lado': a['lado'],
                 'segura': [[R(x), R(y)] for x, y in a['area_segura']]} for a in af]
        up = None
        for a in pc.art:
            if a.get('principal') and a.get('up3d') is not None: up = list(map(float, a['up3d']))
        if up is None:
            for a in pc.art:
                if a.get('up3d') is not None: up = list(map(float, a['up3d'])); break
        d = {'id': pc.id, 'paineis': ps, 'arte': arte, 'so_cor': list(pc.so_cor), 'up3d': up,
             'sem_arte': [{'poly': [[R(x), R(y)] for x, y in n['poly']], 'tipo': n.get('tipo', 'proibido')} for n in pc.no_art],
             'furos': [[[R(x), R(y)] for x, y in c['pts']] for c in pc.extra_cuts if c.get('closed') and len(c['pts']) > 2],
             'cola': [[[R(x), R(y)] for x, y in g['poly']] for g in pc.glue if g.get('poly')]}
        if modulo[:5] in ('E0043', 'E0047'):
            try: d['apice'] = _apice(max(ps, key=lambda p: len(p['plano']))['plano'])
            except Exception: pass
        out.append(d)
    return {'pecas': out, 't': st.t}


def _apice(pts):
    import numpy as np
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
    return [round(float(m[0]), 2), round(float(m[1]), 2)]


def gerar(modulo, C, L, A, t=None, var=None, marca=True, testes=False):
    if isinstance(var, str): var = json.loads(var or '{}')
    var = {k: str(v) for k, v in dict(var or {}).items()}
    mod = importlib.import_module(modulo)
    kw = dict(var)
    if t not in (None, '', 0): kw['t'] = float(t)
    st = mod.build(float(C), float(L), float(A), **kw)
    st.layout()
    tam = ('%gx%gx%g' % (float(C), float(L), float(A))) if float(L) else ('%gx%g' % (float(C), float(A)))
    if var: tam += '_' + '_'.join('%s-%s' % kv for kv in sorted(var.items()))
    M._marca_ativa = bool(marca)
    M.export_svg(st, '/tmp/faca.svg', tam)
    svg = open('/tmp/faca.svg', encoding='utf-8').read()
    if marca: svg = _marca_svg(svg)
    M.export_pdf(st, '/tmp/faca.pdf', tam)
    pdf = open('/tmp/faca.pdf', 'rb').read()
    res = {'svg': svg, 'pdf': pdf, 'legenda': M._legend_lines(st, tam), 'montagem': list(st.montagem),
           'nome': '%s_%s_%s' % (st.code, st.slug, tam), 't': st.t, 'material': st.material,
           'p3d': json.dumps(_p3d(st))}
    try: res['v3d'] = json.dumps(_vit(st, modulo))
    except Exception as ex: res['v3d'] = ''
    if testes:
        r = M.run_tests(st); res['teste_ok'] = bool(r['ok'])
    return res
