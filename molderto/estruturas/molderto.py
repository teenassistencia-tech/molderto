# -*- coding: utf-8 -*-
"""MOLDERTO - biblioteca comum dos geradores de facas (estruturas parametricas).

Convencoes (iguais a E0001, aprovada pelo Paulo):
- Unidade mm, escala 1:1, eixo Y para cima. A faca e vista pelo LADO EXTERNO (impresso) do papel.
- Todas as dobras "away" dobram para longe de quem olha (a impressao fica por fora).
- Corte = linha continua CMYK 0/100/100/0, 0,2 mm. Vinco = tracejado CMYK 100/0/0/0, 0,2 mm.
- Cola = verde claro. Nomes dos paineis em cinza. Cotas e legenda fora da faca.
- C, L, A = medidas INTERNAS uteis. Vinco a vinco = interna + espessura (t) e descontos por camada.

Cada estrutura devolve um objeto Structure com uma ou mais Piece (pecas). Cada Piece e uma arvore
de Panel (poligono + painel pai + eixo de dobra + angulo). O contorno de corte e a uniao dos paineis;
toda divisa entre dois paineis que nao seja vinco vira corte interno (uma unica linha de faca).
"""
import json, math, os, subprocess
import numpy as np
from shapely.geometry import Polygon, LineString, box as sbox, Point
from shapely.ops import unary_union

FOLGA = 0.5          # folga de encaixe por lado em cartao ate 400 g (mm)
SANGRIA = 3.0
SEGURANCA = 3.0


def buf_in(g, d, join_style=1):
    """(04/12 0h17) buffer NEGATIVO robusto: o GEOS 3.11 (shapely 2.0.6 em wheel) devolve VAZIO em alguns poligonos validos
    com aresta curta quase colinear (ex.: E0053 fundo triangular com ponta de 2 mm). So quando o resultado sai vazio e o
    poligono cabe o recuo, refaz em passos menores (mesmo resultado geometrico em mitre). Fora desse caso = igual ao buffer."""
    r = g.buffer(-d, join_style=join_style)
    if not r.is_empty or g.is_empty: return r
    for n in (2, 4, 5, 6, 8, 10, 12):
        q = g
        for _ in range(n):
            q = q.buffer(-d / n, join_style=join_style)
            if q.is_empty: break
        if not q.is_empty: return q
    return r


def R(v):
    return round(float(v), 4)


def fillet(pts, radii, n=8):
    """Arredonda os vertices indicados (dict indice->raio). Devolve polilinha."""
    out = []
    N = len(pts)
    for i, p in enumerate(pts):
        r = radii.get(i, 0)
        if r <= 0:
            out.append((R(p[0]), R(p[1])))
            continue
        a = np.array(pts[i - 1], float); b = np.array(p, float); c = np.array(pts[(i + 1) % N], float)
        u = a - b; lu = np.linalg.norm(u); u /= lu
        v = c - b; lv = np.linalg.norm(v); v /= lv
        ang = math.acos(float(np.clip(u @ v, -1, 1)))
        if ang < 1e-3 or abs(ang - math.pi) < 1e-3:
            out.append((R(p[0]), R(p[1]))); continue
        d = min(r / math.tan(ang / 2), lu * 0.49, lv * 0.49)
        r2 = d * math.tan(ang / 2)
        p1 = b + u * d; p2 = b + v * d
        bis = u + v; bis /= np.linalg.norm(bis)
        cen = b + bis * (r2 / math.sin(ang / 2))
        a1 = math.atan2(p1[1] - cen[1], p1[0] - cen[0]); a2 = math.atan2(p2[1] - cen[1], p2[0] - cen[0])
        da = a2 - a1
        while da > math.pi: da -= 2 * math.pi
        while da < -math.pi: da += 2 * math.pi
        n_ = max(2, min(n, int(abs(da) * r2 / 0.8)))
        for k in range(n_ + 1):
            tt = a1 + da * k / n_
            out.append((R(cen[0] + r2 * math.cos(tt)), R(cen[1] + r2 * math.sin(tt))))
    return out


def rect(x0, y0, x1, y1):
    return [(R(x0), R(y0)), (R(x1), R(y0)), (R(x1), R(y1)), (R(x0), R(y1))]


def circle(cx, cy, r, n=48):
    return [(R(cx + r * math.cos(2 * math.pi * k / n)), R(cy + r * math.sin(2 * math.pi * k / n))) for k in range(n)]


def rrect(x0, y0, x1, y1, r):
    return fillet(rect(x0, y0, x1, y1), {0: r, 1: r, 2: r, 3: r})


class Panel:
    def __init__(self, pid, pt, en, role, pts, parent=None, axis=None, angle=90.0, cover=None):
        self.id = pid; self.pt = pt; self.en = en; self.role = role
        self.pts = [(R(x), R(y)) for x, y in pts]
        self.parent = parent; self.axis = axis; self.angle = angle
        self.cover = cover  # poligono "cheio" para o teste de cobertura (quando ha recorte de dedo etc.)

    @property
    def poly(self):
        return Polygon(self.pts)


class Piece:
    def __init__(self, pid, pt, en):
        self.id = pid; self.pt = pt; self.en = en
        self.panels = {}
        self.extra_cuts = []   # [{'pts':[], 'closed':bool, 'nome':str}]
        self.glue = []         # [{'panel':id,'target':id,'poly':[], 'lado':'frente'|'verso', 'recebe':[] }]
        self.art = []          # [{'panel':id,'up3d':(x,y,z),'principal':bool,'nota':str}]
        self.no_art = []       # [{'poly':[], 'motivo':str}]
        self.so_cor = []       # ids de paineis visiveis que aceitam so cor (sem logo/texto)
        self.box = None        # {'bbox':(x0,x1,y0,y1,z0,z1),'faces':[...]}  faces exigidas: 'x0','x1','y0','y1','z0','z1'
        self.cotas_h = []; self.cotas_v = []
        self.checks = []       # (descricao, medido, esperado, tolerancia)
        self.vincos_extra = [] # (rodada 4) [{'id':str,'pts':[p1,p2],'nota':str}] vinco que fecha um laco (2 paineis vizinhos sem ser pai/filho) ou vinco de achatar dentro de um painel

    def add(self, *a, **k):
        p = Panel(*a, **k); self.panels[p.id] = p; return p

    def swap_ids(self, a, b):
        """(28/11, revisao geral) troca os ids de 2 paineis (ex.: peca vista por baixo: id PE com nome 'Parede direita').
        Atualiza pai, cola (panel/target), arte e so_cor; nomes e geometria ficam."""
        m = {a: b, b: a}
        f = lambda k: m.get(k, k)
        new = {}
        for p in self.panels.values():
            p.id = f(p.id); p.parent = f(p.parent) if p.parent else p.parent
            new[p.id] = p
        self.panels = new
        for g in self.glue: g['panel'] = f(g['panel']); g['target'] = f(g['target'])
        for x in self.art: x['panel'] = f(x['panel'])
        self.so_cor = [f(k) for k in self.so_cor]
        if hasattr(self, 'so_cor_info'): self.so_cor_info = {f(k): v for k, v in self.so_cor_info.items()}
        for v in getattr(self, 'so_cor_info', {}).values():   # (28/11 11h17, banca arte E0058) o VALOR cor_de tambem troca (antes a orelha copiava a cor da parede oposta)
            if v.get('cor_de'): v['cor_de'] = f(v['cor_de'])

    def translate(self, dx, dy):
        mv = lambda pts: [(R(x + dx), R(y + dy)) for x, y in pts]
        for p in self.panels.values():
            p.pts = mv(p.pts)
            if p.axis: p.axis = mv(p.axis)
            if p.cover: p.cover = mv(p.cover)
        for c in self.extra_cuts: c['pts'] = mv(c['pts'])
        for g in self.glue:
            g['poly'] = mv(g['poly'])
            if g.get('recebe'): g['recebe'] = mv(g['recebe'])
        for n in self.no_art: n['poly'] = mv(n['poly'])
        for v in self.vincos_extra: v['pts'] = mv(v['pts'])
        for inf in getattr(self, 'so_cor_info', {}).values():   # (27/11 1h17)
            if inf.get('poligono_sangria'): inf['poligono_sangria'] = mv(inf['poligono_sangria'])
            if inf.get('visivel'): inf['visivel'] = mv(inf['visivel'])   # (27/11 2h17, banca arte) triangulo visivel da petala tambem acompanha a faca
            if inf.get('furos'): inf['furos'] = [mv(f) for f in inf['furos']]   # (28/11 12h17, banca arte E0061) furos de painel so-cor (berco) no JSON para o 3D
        for a in self.art:
            if a.get('visivel'): a['visivel'] = mv(a['visivel'])
            if a.get('area_logo'): a['area_logo'] = mv(a['area_logo'])   # (rodada 8)
            if a.get('area_etiqueta'): a['area_etiqueta'] = mv(a['area_etiqueta'])   # (09/12 02h17, banca arte E0102) campo de etiqueta da lombada
            if a.get('poligono'): a['poligono'] = mv(a['poligono'])
        self.cotas_h = [(a + dx, b + dx, t) for a, b, t in self.cotas_h]
        self.cotas_v = [(a + dy, b + dy, t) for a, b, t in self.cotas_v]
        if self.box:
            x0, x1, y0, y1, z0, z1 = self.box['bbox']
            self.box['bbox'] = (x0 + dx, x1 + dx, y0 + dy, y1 + dy, z0, z1)
            if self.box.get('bbox_cobertura'):
                a0, a1, b0, b1, c0, c1 = self.box['bbox_cobertura']
                self.box['bbox_cobertura'] = (a0 + dx, a1 + dx, b0 + dy, b1 + dy, c0, c1)
            if self.box.get('planos_extra'):
                self.box['planos_extra'] = {k: (ax, v + (dx if ax == 0 else dy if ax == 1 else 0)) for k, (ax, v) in self.box['planos_extra'].items()}
            if self.box.get('planos3d'):   # (rodada 7) planos quaisquer n.p = d (caixas poligonais / paredes inclinadas)
                self.box['planos3d'] = {k: (n, R(d + n[0] * dx + n[1] * dy)) for k, (n, d) in self.box['planos3d'].items()}
                self.box['faces3d'] = {k: [(R(x + dx), R(y + dy), z) for x, y, z in pts] for k, pts in self.box['faces3d'].items()}
            if self.box.get('planos_extra3d'):   # (27/11 4h17) planos internos 3D tambem acompanham a faca (antes so funcionava com n_x = n_y = 0)
                self.box['planos_extra3d'] = {k: (n, R(d + n[0] * dx + n[1] * dy)) for k, (n, d) in self.box['planos_extra3d'].items()}

    # ---------- geometria plana ----------
    def union(self):
        return unary_union([p.poly.buffer(0) for p in self.panels.values()])

    def bounds(self):
        return self.union().bounds

    def creases(self):
        return [(p.id, p.axis) for p in self.panels.values() if p.axis] + [(v['id'], v['pts']) for v in self.vincos_extra]

    def creases_drawn(self):
        """Vincos como desenhados na faca: interrompidos 0,5 mm antes de fendas/furos/recortes (cortes fechados)."""
        holes = unary_union([Polygon(c['pts']).buffer(c.get('recuo_vinco', 0.5)) for c in self.extra_cuts if c.get('closed') and len(c['pts']) > 2] or [Polygon()])   # (29/11 10h17, banca vinco E0078) fenda SOBRE o vinco: recuo_vinco 1,5 mm (ponta da fenda nao vira trinca)
        out = []
        pontes = {v['id'] for v in self.vincos_extra if v.get('ponte')}   # (27/11 1h17) ponte (nick): trecho sem corte e SEM vinco
        for pid, ax in self.creases():
            if pid in pontes: continue
            if getattr(self.panels.get(pid), 'macio', False): continue   # (28/11 21h17, E0071) curva suave: dobra so no 3D, NAO vincar (parede curva facetada)
            rc = getattr(self.panels.get(pid), 'vinco_recuo', None) if pid in self.panels else None
            if rc:   # (27/11 1h17) vinco desenhado mais curto que a divisa (ex.: parar 2 mm antes de um vertice de 5 vincos); a divisa NAO vira corte
                L_ = LineString(ax); a_, b_ = rc
                from shapely.ops import substring as _sub
                ax = list(_sub(L_, a_, L_.length - b_).coords)
            g = LineString(ax).difference(holes) if not holes.is_empty else LineString(ax)
            for gg in getattr(g, 'geoms', [g]):
                if gg.length > 0.3: out.append((pid, [(R(x), R(y)) for x, y in gg.coords]))
        return out

    def internal_cuts(self):
        """Divisas entre paineis que nao sao vinco = corte (linha unica de faca)."""
        segs = []
        ps = list(self.panels.values())
        hinges = {}
        for p in ps:
            if p.axis:
                hinges.setdefault(frozenset((p.id, p.parent)), []).append(LineString(p.axis))
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                A, B = ps[i].poly, ps[j].poly
                if A.distance(B) > 1e-6: continue
                inter = A.boundary.intersection(B.boundary)
                if inter.is_empty: continue
                for h in hinges.get(frozenset((ps[i].id, ps[j].id)), []) + [LineString(v['pts']) for v in self.vincos_extra]:
                    inter = inter.difference(h.buffer(0.002, cap_style=2))
                geoms = getattr(inter, 'geoms', [inter])
                for g in geoms:
                    if g.geom_type == 'LineString' and g.length > 0.02:
                        segs.append([(R(x), R(y)) for x, y in g.coords])
                    elif g.geom_type == 'MultiLineString':
                        for gg in g.geoms:
                            if gg.length > 0.02: segs.append([(R(x), R(y)) for x, y in gg.coords])
        return segs

    # ---------- dobra 3D ----------
    def fold3d(self, frac=1.0):
        T = {}
        order = []
        pend = list(self.panels.values())
        while pend:
            for p in list(pend):
                if p.parent is None or p.parent in T:
                    if p.parent is None:
                        T[p.id] = np.eye(4)
                    else:
                        T[p.id] = T[p.parent] @ _rot_axis(p.axis[0], p.axis[1], math.radians(p.angle * frac))
                    pend.remove(p); order.append(p.id)
        out = {}
        for pid in order:
            p = self.panels[pid]
            P = np.array([[x, y, 0, 1] for x, y in p.pts]).T
            out[pid] = (T[pid], (T[pid] @ P)[:3].T)
        return out

    def orient_axes(self):
        """Orienta cada eixo para que a rotacao (regra da mao direita) por +angulo dobre para longe de quem olha."""
        for p in self.panels.values():
            if not p.axis: continue
            c = p.poly.representative_point()
            M = _rot_axis(p.axis[0], p.axis[1], 0.2)
            z = (M @ np.array([c.x, c.y, 0, 1]))[2]
            if z > 0:
                p.axis = [p.axis[1], p.axis[0]]


def _rot_axis(p1, p2, ang):
    d = np.array([p2[0] - p1[0], p2[1] - p1[1], 0.0]); d /= np.linalg.norm(d)
    c, s = math.cos(ang), math.sin(ang); x, y, z = d
    Rm = np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                   [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                   [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
    M = np.eye(4); M[:3, :3] = Rm; o = np.array([p1[0], p1[1], 0.0]); M[:3, 3] = o - Rm @ o
    return M


class Structure:
    def __init__(self, code, slug, pt, en, categoria, norma, params, t, material, variacoes, montagem):
        self.code = code; self.slug = slug; self.pt = pt; self.en = en
        self.categoria = categoria; self.norma = norma
        self.params = params; self.t = t; self.material = material
        self.variacoes = variacoes; self.montagem = montagem
        self.pieces = []

    def layout(self, gap=34):
        x = 0
        for pc in self.pieces:
            pc.orient_axes()
            b = pc.bounds()
            pc.translate(x - b[0], -b[1])
            b = pc.bounds()
            x = b[2] + gap


# =====================================================================
#                          TESTE AUTOMATICO
# =====================================================================
def run_tests(st):
    t = st.t
    tol = t + 0.5       # o modelo 3D dobra com espessura zero; os descontos de espessura (ate 2t) aparecem como desvio
    res = {'tolerancia_mm': R(tol), 'pecas': {}, 'ok': True}
    for pc in st.pieces:
        r = {}
        fails = []
        polys = {k: p.poly for k, p in pc.panels.items()}
        # 1. contorno
        bad = [k for k, g in polys.items() if (not g.is_valid) or (not g.is_simple) or g.area < 0.5]
        U = pc.union()
        r['1_contorno_fechado'] = (U.geom_type == 'Polygon' and U.is_valid and not bad and len(U.interiors) == 0)
        vs = _v_refugo(U) if U.geom_type == 'Polygon' else []
        r['1_sem_v_de_refugo_agudo'] = not vs     # (28/11, banca corte) V de refugo com abertura < 20 graus nao sai em faca de aco
        if vs: fails.append('V de refugo < 20 graus: %s' % vs)
        soltos = [s_ for s_ in pc.internal_cuts() if LineString(s_).length < 1.0 and U.geom_type == 'Polygon' and LineString(s_).distance(U.exterior) > 0.01]
        r['1_sem_microcorte_solto'] = not soltos      # (28/11, revisao geral) corte interno < 1 mm que nao encosta no contorno
        if soltos: fails.append('microcorte solto: %s' % soltos)
        if not r['1_contorno_fechado']:
            fails.append('contorno: tipo=%s validos=%s invalidos=%s furos=%d' % (U.geom_type, U.is_valid, bad, len(getattr(U, 'interiors', []))))
        # 2. sobreposicao na faca plana
        ks = list(polys)
        ov = [(a, b, R(polys[a].intersection(polys[b]).area)) for i, a in enumerate(ks) for b in ks[i + 1:]
              if polys[a].intersection(polys[b]).area > 1e-3]
        r['2_sem_sobreposicao_plana'] = not ov
        if ov: fails.append('sobreposicao plana: %s' % ov)
        # 3. vincos sobre a divisa pai/filho
        hb = []
        for p in pc.panels.values():
            if not p.axis: continue
            ls = LineString(p.axis)
            if ls.length < 1 or ls.difference(polys[p.id].boundary.buffer(0.005)).length > 0.01 \
               or ls.difference(polys[p.parent].boundary.buffer(0.005)).length > 0.01:
                hb.append(p.id)
        r['3_vincos_na_divisa'] = not hb
        if hb: fails.append('vinco fora da divisa: %s' % hb)
        # 4. medidas
        cm = [(d, R(m), R(e)) for d, m, e, tl in pc.checks if abs(m - e) > tl]
        r['4_medidas'] = not cm
        r['4_medidas_lista'] = [(d, R(m), R(e)) for d, m, e, tl in pc.checks]
        if cm: fails.append('medidas: %s' % cm)
        # 5. montagem virtual
        if pc.box.get('teste_curvo'):   # (27/11, 23h17) caixa de faces CURVAS (travesseiro, cone): montagem virtual propria da estrutura
            pc.box['teste_curvo'](pc, tol, polys, r, fails)
            _secao6_arte(pc, polys, U, r, fails)
            r['falhas'] = fails
            if fails: res['ok'] = False
            res['pecas'][pc.id] = r
            continue
        if pc.box.get('planos3d'):   # (rodada 7) caixa poligonal/inclinada: teste generico por planos
            _secao5_planos(pc, tol, polys, r, fails)
            _secao6_arte(pc, polys, U, r, fails)
            r['falhas'] = fails
            if fails: res['ok'] = False
            res['pecas'][pc.id] = r
            continue
        f3 = pc.fold3d()
        x0, x1, y0, y1, z0, z1 = pc.box['bbox']
        planes = {'x0': (0, x0), 'x1': (0, x1), 'y0': (1, y0), 'y1': (1, y1), 'z0': (2, z0), 'z1': (2, z1)}
        planes.update(pc.box.get('planos_extra', {}))   # planos internos (ex.: lateral interna rolada); nao entram na cobertura das faces
        lo = np.array([x0, y0, z0]); hi = np.array([x1, y1, z1])
        onface = {}; maxdev = 0; out_of_box = []
        for pid, (T, P) in f3.items():
            if pid not in pc.box.get('fora_ok', ()) and ((P < lo - tol).any() or (P > hi + tol).any()):   # (29/11 11h17, E0008 fita) fora_ok tambem no teste por caixa (lingua de puxar alem da borda)
                out_of_box.append(pid)
            best = None
            for fn, (ax, val) in planes.items():
                dev = float(np.abs(P[:, ax] - val).max())
                if best is None or dev < best[1]: best = (fn, dev)
            onface[pid] = best
            maxdev = max(maxdev, best[1])
        r['5_erro_montagem_mm'] = R(maxdev)
        r['5_paineis_no_plano'] = maxdev <= tol and not out_of_box
        if not r['5_paineis_no_plano']:
            fails.append('paineis fora do plano/caixa: %s fora=%s' % ({k: (v[0], R(v[1])) for k, v in onface.items() if v[1] > tol}, out_of_box))

        def proj(pid, fn, cover=False):
            ax = planes[fn][0]
            o = [i for i in range(3) if i != ax]
            p = pc.panels[pid]
            if cover and p.cover:
                Pc = (f3[pid][0] @ np.array([[x, y, 0, 1] for x, y in p.cover]).T)[:3].T
            else:
                Pc = f3[pid][1]
            return Polygon([(a, b) for a, b in Pc[:, o]]).buffer(0)
        holes = {}
        for fn in pc.box['faces']:
            ax, val = planes[fn]
            o = [i for i in range(3) if i != ax]
            cb = pc.box.get('bbox_cobertura', pc.box['bbox'])   # faces exigidas so no corpo (ex.: aba de pendurar fora do corpo)
            rng = [(cb[0], cb[1]), (cb[2], cb[3]), (cb[4], cb[5])]
            target = sbox(rng[o[0]][0], rng[o[1]][0], rng[o[0]][1], rng[o[1]][1])
            cov = unary_union([proj(pid, fn, True) for pid, b in onface.items() if b[0] == fn and b[1] <= tol] or [Polygon()])
            unc = target.difference(cov)
            hole = unc.buffer(-tol / 2)
            if not hole.is_empty: holes[fn] = R(unc.area)
        r['5_caixa_fecha_sem_buracos'] = not holes
        if holes: fails.append('buracos nas faces (mm2): %s' % holes)
        # faces principais sobrepostas
        fo = []
        fs = [k for k, p in pc.panels.items() if p.role == 'face']
        for i, a in enumerate(fs):
            for b in fs[i + 1:]:
                if onface[a][0] == onface[b][0]:
                    ar = proj(a, onface[a][0]).intersection(proj(b, onface[b][0])).area
                    if ar > 1.0: fo.append((a, b, R(ar)))
        r['5_sem_faces_sobrepostas'] = not fo
        if fo: fails.append('faces sobrepostas: %s' % fo)
        # cola encosta no alvo
        gb = []
        for g in pc.glue:
            if g.get('peca_alvo'): continue   # (29/11 12h17, E0080) cola numa OUTRA peca (ex.: aba da alca colada na parede da bandeja): conferida pela posicao_pecas da estrutura
            a, b = g['panel'], g['target']
            fa = onface[a][0]
            ax, val = planes[fa]
            devb = float(np.abs(f3[b][1][:, ax] - val).max())
            if devb > tol: gb.append((a, b, 'nao coplanar')); continue
            pa = proj(a, fa); pb = proj(b, fa)
            pg_ = pa
            if g.get('poly'):     # area de cola real (recuada do vinco) tem que pousar no alvo
                Pg = (f3[a][0] @ np.array([[x, y, 0, 1] for x, y in g['poly']]).T)[:3].T
                pg_ = Polygon([(u, v) for u, v in Pg[:, [i for i in range(3) if i != ax]]]).buffer(0)
            frac = pg_.intersection(pb.buffer(0.01)).area / pg_.area
            if frac < 0.9: gb.append((a, b, 'contato %.0f%%' % (frac * 100)))
            if g.get('recebe'):
                Pr = (f3[b][0] @ np.array([[x, y, 0, 1] for x, y in g['recebe']]).T)[:3].T
                o = [i for i in range(3) if i != ax]
                pr = Polygon([(u, v) for u, v in Pr[:, o]]).buffer(0)
                if pr.symmetric_difference(pa).area > 0.1 * pa.area: gb.append((a, b, 'area recebe-cola fora do pouso real da aba'))
        # (rodada 4) vinco de laco: os 2 paineis que dividem o vinco extra tem que levar a linha para o mesmo lugar no 3D
        vb = []
        for v in pc.vincos_extra:
            ls = LineString(v['pts'])
            donos = [k for k, g in polys.items() if ls.difference(g.boundary.buffer(0.005)).length < 0.01]
            if len(donos) == 2:
                E = np.array([[x, y, 0, 1] for x, y in v['pts']]).T
                d = float(np.abs((f3[donos[0]][0] @ E)[:3] - (f3[donos[1]][0] @ E)[:3]).max())
                if d > tol: vb.append((v['id'], donos, R(d)))
            elif len(donos) > 2 or not any(Polygon(polys[k]).buffer(0.01).contains(ls) for k in polys):
                vb.append((v['id'], 'vinco extra fora de painel/divisa'))
        r['5_vincos_extra_fecham'] = not vb
        if vb: fails.append('vinco extra nao fecha: %s' % vb)
        r['5_cola_encosta_no_alvo'] = not gb
        if gb: fails.append('cola: %s' % gb)
        # 6. arte
        ab = []
        for a in pc.art:
            pg = polys[a['panel']]
            safe = buf_in(pg, SEGURANCA)
            if safe.is_empty or not U.buffer(0.01).contains(pg): ab.append(a['panel'])
        r['6_arte_dentro_da_faca'] = not ab and len([a for a in pc.art if a.get('principal')]) <= 1
        if ab: fails.append('arte: %s' % ab)
        r['falhas'] = fails
        if fails: res['ok'] = False
        res['pecas'][pc.id] = r
    return res


def _v_refugo(U, lim=20.0, lmin=0.3):
    """Vertices concavos do contorno cuja abertura (refugo entre 2 bordas) e menor que lim graus, com as 2 bordas >= lmin mm."""
    P = U.simplify(0.005)
    pts = list(P.exterior.coords)[:-1]
    if P.exterior.is_ccw is False: pts = pts[::-1]
    out = []
    n = len(pts)
    for i in range(n):
        a, b, c = np.array(pts[i - 1]), np.array(pts[i]), np.array(pts[(i + 1) % n])
        u, v = a - b, c - b
        la, lc = np.linalg.norm(u), np.linalg.norm(v)
        if la < lmin or lc < lmin: continue
        cr = u[0] * v[1] - u[1] * v[0]
        ang = math.degrees(math.atan2(abs(cr), u @ v))
        if cr > 0 and ang < lim:      # ccw: vertice concavo quando a curva vira para a direita (refugo entra na peca)
            out.append((R(b[0]), R(b[1]), R(ang)))
    return out


def _base_plano(n):
    n = np.array(n, float); n /= np.linalg.norm(n)
    ref = np.array([0, 1.0, 0]) if abs(n[1]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(ref, n); u /= np.linalg.norm(u); v = np.cross(n, u)
    return n, u, v


def _secao5_planos(pc, tol, polys, r, fails):
    """(rodada 7) Montagem virtual para caixas com faces em planos quaisquer.
    box['planos3d'] = {nome: (n, d)} com n unitario para FORA (corpo convexo: n.p <= d);
    box['faces3d'] = {nome: [pontos 3D do poligono da face exigida]}; box['planos_extra3d'] opcional (planos internos)."""
    f3 = pc.fold3d()
    planes = {k: (np.array(n, float), float(d)) for k, (n, d) in pc.box['planos3d'].items()}
    allp = dict(planes); allp.update({k: (np.array(n, float), float(d)) for k, (n, d) in pc.box.get('planos_extra3d', {}).items()})
    onface = {}; maxdev = 0; fora = []
    for pid, (T, P) in f3.items():
        if pid not in pc.box.get('fora_ok', ()) and any((P @ n - d).max() > tol for n, d in planes.values()): fora.append(pid)   # (27/11) fora_ok: pecas que saem do corpo convexo de proposito (alca acima da cumeeira)
        best = min(((fn, float(np.abs(P @ n - d).max())) for fn, (n, d) in allp.items()), key=lambda a: a[1])
        onface[pid] = best; maxdev = max(maxdev, best[1])
    r['5_erro_montagem_mm'] = R(maxdev)
    r['5_paineis_no_plano'] = maxdev <= tol and not fora
    if not r['5_paineis_no_plano']:
        fails.append('paineis fora do plano/caixa: %s fora=%s' % ({k: (v[0], R(v[1])) for k, v in onface.items() if v[1] > tol}, fora))

    def proj(pid, fn, pts=None, cover=False):
        n, u, v = _base_plano(allp[fn][0])
        p = pc.panels[pid]
        src = pts if pts is not None else (p.cover if (cover and p.cover) else p.pts)
        P = (f3[pid][0] @ np.array([[x, y, 0, 1] for x, y in src]).T)[:3].T
        return Polygon([(a @ u, a @ v) for a in P]).buffer(0)
    holes = {}
    for fn, pts in pc.box['faces3d'].items():
        n, u, v = _base_plano(planes[fn][0])
        target = Polygon([(np.array(a) @ u, np.array(a) @ v) for a in pts]).buffer(0)
        cov = unary_union([proj(pid, fn, cover=True) for pid, b in onface.items() if b[0] == fn and b[1] <= tol] or [Polygon()])
        unc = target.difference(cov)
        if not unc.buffer(-tol / 2).is_empty: holes[fn] = R(unc.area)
    r['5_caixa_fecha_sem_buracos'] = not holes
    if holes: fails.append('buracos nas faces (mm2): %s' % holes)
    fo = []
    fs = [k for k, p in pc.panels.items() if p.role == 'face']
    for i, a in enumerate(fs):
        for b in fs[i + 1:]:
            if onface[a][0] == onface[b][0]:
                ar = proj(a, onface[a][0]).intersection(proj(b, onface[b][0])).area
                if ar > 1.0: fo.append((a, b, R(ar)))
    r['5_sem_faces_sobrepostas'] = not fo
    if fo: fails.append('faces sobrepostas: %s' % fo)
    gb = []
    for g in pc.glue:
        if g.get('peca_alvo'): continue   # (29/11 12h17) cola em outra peca
        a, b = g['panel'], g['target']; fa = onface[a][0]; n, d = allp[fa]
        if float(np.abs(f3[b][1] @ n - d).max()) > tol: gb.append((a, b, 'nao coplanar')); continue
        pg_ = proj(a, fa, g.get('poly') or None); pb = proj(b, fa)
        frac = pg_.intersection(pb.buffer(0.01)).area / pg_.area
        if frac < 0.9: gb.append((a, b, 'contato %.0f%%' % (frac * 100)))
    r['5_cola_encosta_no_alvo'] = not gb
    if gb: fails.append('cola: %s' % gb)
    r['5_vincos_extra_fecham'] = True
    r['5_metodo'] = 'planos3d (faces em planos quaisquer)'


def _secao6_arte(pc, polys, U, r, fails):
    ab = []
    for a in pc.art:
        pg = polys[a['panel']]
        if buf_in(pg, SEGURANCA).is_empty or not U.buffer(0.01).contains(pg): ab.append(a['panel'])
    r['6_arte_dentro_da_faca'] = not ab and len([a for a in pc.art if a.get('principal')]) <= 1
    if ab: fails.append('arte: %s' % ab)


# =====================================================================
#                              SAIDAS
# =====================================================================
def circulo_inscrito(g, tol=0.05):
    """(04/12, aviso do site) maior circulo inscrito -> (cx, cy, r). Usa shapely.maximum_inscribed_circle (shapely >= 2.1);
    no shapely 2.0.6 do Pyodide (nao tem a funcao) cai no polo de inacessibilidade (polylabel) + distancia ao contorno.
    NUNCA usar maximum_inscribed_circle(...).coords[1] direto nos geradores."""
    import shapely
    if hasattr(shapely, 'maximum_inscribed_circle'):
        c = shapely.maximum_inscribed_circle(g, tol)
        (x0, y0), (x1, y1) = c.coords[0], c.coords[1]
        return x0, y0, math.hypot(x1 - x0, y1 - y0)
    from shapely.ops import polylabel
    p = polylabel(g, tol)
    return p.x, p.y, g.boundary.distance(p)


def _area_logo_auto(safe, up):
    """(28/11, banca arte) maior retangulo deitado (largura/altura 1 a 3, alinhado ao 'para cima') dentro da area segura,
    CENTRADO (centroide da area segura; se cair fora, polo de inacessibilidade)."""
    import shapely
    from shapely import affinity
    ang = math.degrees(math.atan2(up[1], up[0])) - 90.0          # gira a face para o 'para cima' virar +Y
    S = affinity.rotate(safe, -ang, origin=(0, 0))
    cands = []
    ce = S.centroid
    if S.buffer(-1.0).contains(ce): cands.append((ce.x, ce.y, 1.02))   # centroide tem preferencia (2%)
    c = circulo_inscrito(S, 0.05)[:2]
    cands.append((c[0], c[1], 1.0))
    best = None
    span = max(S.bounds[2] - S.bounds[0], S.bounds[3] - S.bounds[1])
    for cx, cy, pref in cands:
        for ratio in (1.0, 1.5, 2.0, 2.5, 3.0):
            lo, hi = 0.0, span
            for _ in range(32):
                h = (lo + hi) / 2; w = h * ratio
                if S.contains(sbox(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)): lo = h
                else: hi = h
            sc = lo * lo * ratio * pref
            if lo > 0 and (best is None or sc > best[0]): best = (sc, lo * ratio, lo, cx, cy)
    if not best or best[2] < 5: return None
    _, w, h, cx, cy = best
    w *= 0.999; h *= 0.999
    q = affinity.rotate(sbox(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), ang, origin=(0, 0))
    return [(R(x), R(y)) for x, y in q.exterior.coords[:-1]]


def _art_faces(pc):
    f3 = pc.fold3d()
    out = []
    for a in pc.art:
        p = pc.panels[a['panel']]
        Rm = f3[p.id][0][:3, :3]
        if a.get('para_cima_plano'):     # (rodada 6) face vista em outro estado (ex.: verso de parede que cai aberta): direcao dada na faca plana
            v = np.array(list(a['para_cima_plano']) + [0.0], float)
        else:
            v = Rm.T @ np.array(a['up3d'], float)
        n = math.hypot(v[0], v[1]) or 1
        pg = Polygon(a['poligono']) if a.get('poligono') else p.poly   # (28/11) face de arte menor que o painel (ex.: cone sem a sobreposicao colada)
        proib = unary_union([Polygon(n['poly']).buffer(0) for n in pc.no_art if n.get('tipo', 'proibido') == 'proibido'] or [Polygon()])
        evit = unary_union([Polygon(n['poly']).buffer(0) for n in pc.no_art if n.get('tipo') == 'evitar_texto'] or [Polygon()])
        safe = buf_in(pg, SEGURANCA, join_style=2)
        if not proib.is_empty:
            safe = safe.difference(proib.buffer(SEGURANCA))   # fenda, furo, visor, recorte e cola ficam a 3 mm da arte importante
        if not evit.is_empty and a.get('lado', 'frente') != 'verso':   # evitar_texto da lista vale para o lado impresso; o verso usa 'visivel'
            safe = safe.difference(evit.buffer(SEGURANCA))    # (rodada 4) area coberta por outra aba/tampa ou sobre vinco de achatar: so cor, sem logo/texto
        if a.get('visivel'):
            safe = safe.intersection(buf_in(Polygon(a['visivel']), SEGURANCA, join_style=2))
        ilhas = []
        if safe.geom_type != 'Polygon':
            gs = sorted([g for g in getattr(safe, 'geoms', []) if g.geom_type == 'Polygon'], key=lambda g: -g.area)
            if a.get('ilhas_seguras') and a.get('area_logo'):   # (29/11 19h17, banca arte E0083 verso curto) area_logo dada: a parte que a contem vira a area segura principal
                _cl = Polygon(a['area_logo']).centroid
                gs.sort(key=lambda g: 0 if g.buffer(0.01).contains(_cl) else 1)
            safe = gs[0]
            ilhas = [g for g in gs[1:] if g.area >= 100] if a.get('ilhas_seguras') else []   # (29/11 15h17, E0081) miolo das portas: ilhas de area segura (so quando a face pede)
        outras = unary_union([pc.panels[b['panel']].poly for b in pc.art if b['panel'] != p.id] + [Polygon(b['poligono']).buffer(0) for b in pc.art if b['panel'] != p.id and b.get('poligono')] or [Polygon()])   # (29/11 1h17, E0073) face de arte com poligono proprio (faixa) tambem barra a sangria das outras
        _bs = [Polygon(inf['visivel']).buffer(0) for k_, inf in getattr(pc, 'so_cor_info', {}).items() if inf.get('barra_sangria') and inf.get('visivel') and k_ != p.id]
        if _bs: outras = unary_union([outras] + _bs)   # (29/11 16h17, banca arte E0082) faixa so-cor visivel com barra_sangria: a sangria da face vizinha nao entra nela
        sang = pg.buffer(SANGRIA, join_style=2).difference(outras).union(pg).buffer(0)
        sang = sang.intersection(pc.union().buffer(SANGRIA, join_style=2)).buffer(0)   # (27/11 4h17, banca arte) sangria nunca passa de corte + 3 mm (ponta de mitra do triangulo)
        if not proib.is_empty:
            proib_s = unary_union([Polygon(n['poly']).buffer(-SANGRIA if n.get('sangria_entra') else 0) for n in pc.no_art if n.get('tipo', 'proibido') == 'proibido'] or [Polygon()])   # (29/11 12h17, banca arte E0080) furo com sangria_entra: a tinta entra 3 mm no refugo do furo
            sang = sang.difference(proib_s).buffer(0)   # (28/11, revisao geral) cola/fenda/furo/visor recortados da sangria (antes o union(pg) devolvia)
        if sang.geom_type != 'Polygon': sang = max(sang.geoms, key=lambda g: g.area)
        alogo = a.get('area_logo')
        if a.get('principal') and not alogo and not safe.is_empty:
            alogo = _area_logo_auto(safe, (v[0] / n, v[1] / n))   # (28/11, revisao geral) face principal nunca sai com area_logo nula
        out.append({'painel': p.id, 'nome_pt': p.pt, 'nome_en': p.en, 'poligono': a.get('poligono') or p.pts,
                    'poligono_sangria': [(R(x), R(y)) for x, y in sang.exterior.coords[:-1]],
                    'poligono_sangria_furos': [[(R(x), R(y)) for x, y in h.coords[:-1]] for h in sang.interiors],
                    'vizinhas_por_vinco': [q.id for q in pc.panels.values() if q.id != p.id and any(b['panel'] == q.id for b in pc.art) and (q.parent == p.id or p.parent == q.id)],
                    'para_cima': [R(v[0] / n), R(v[1] / n)],
                    'area_segura': [(R(x), R(y)) for x, y in safe.exterior.coords[:-1]],
                    'area_segura_furos': [[(R(x), R(y)) for x, y in h.coords[:-1]] for h in safe.interiors],
                    **({'area_segura_ilhas': [[(R(x), R(y)) for x, y in g.exterior.coords[:-1]] for g in ilhas]} if ilhas else {}),
                    'principal_logo': bool(a.get('principal')), 'nota': a.get('nota', ''), 'area_logo': alogo,
                    'area_logo_auto': bool(alogo) and not a.get('area_logo'),
                    'lado': a.get('lado', 'frente'),
                    'visivel': a.get('visivel'), 'paineis': a.get('paineis'),
                    **({'posicao_relogio_h': a['posicao_relogio_h']} if 'posicao_relogio_h' in a else {}),
                    **{k_: a[k_] for k_ in ('sai_ao_abrir', 'altura_util_mm', 'area_etiqueta') if k_ in a},   # (08/12 01h17, banca arte E0099) face que sai ao abrir (rasgar a fita) / altura util curta   # (03/12 0h17, banca arte E0092) posicao da parede na caixa montada (12 h = atras, 6 h = frente)
                    'furos_painel': _furos_painel(pc, pg)})   # (29/11 10h17, banca arte E0078) corte fechado que atravessa o vinco (fenda no vinco) recortado por painel, para o 3D furar cada face   # (29/11 1h17, E0073) face de arte que cobre varios paineis sem vinco (faixa da parede redonda)   # (28/11 21h17, banca arte E0071) faixa visivel estruturada (ex.: parede do fundo sob a tampa) para o 3D/editor   # (rodada 6) 'verso' = lado sem impressao padrao (pede impressao frente e verso; no verso a imagem sai espelhada em X na faca)
    return out


def _furos_painel(pc, pg):
    """(29/11 10h17) cortes fechados (fenda, furo, visor) que tocam este painel, recortados pelo poligono do painel."""
    out = []
    for c in pc.extra_cuts:
        if not c.get('closed') or len(c['pts']) < 3: continue
        g = Polygon(c['pts']).buffer(0).intersection(pg)
        for gg in getattr(g, 'geoms', [g]):
            if gg.geom_type == 'Polygon' and gg.area > 0.01:
                out.append({'nome': c.get('nome', ''), 'poligono': [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]})
    return out


def _emenda_curtos(trajs, lmin=2.0):
    """Emenda cada trajeto aberto mais curto que lmin a um vizinho que comeca/termina no mesmo ponto (escolhe o mais alinhado)."""
    L = lambda t_: sum(math.dist(t_[i], t_[i + 1]) for i in range(len(t_) - 1))
    trajs = [list(t_) for t_ in trajs]
    mudou = True
    while mudou:
        mudou = False
        for i, a in enumerate(trajs):
            if a[0] == a[-1] or L(a) >= lmin: continue
            best = None
            for j, b in enumerate(trajs):
                if j == i or b[0] == b[-1]: continue
                for ea, eb in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
                    if math.dist(a[ea], b[eb]) < 1e-3:
                        da = np.subtract(a[ea], a[1 if ea == 0 else -2]); db = np.subtract(b[1 if eb == 0 else -2], b[eb])
                        cosv = float(da @ db / ((np.linalg.norm(da) * np.linalg.norm(db)) or 1))
                        if best is None or cosv > best[0]: best = (cosv, j, ea, eb)
            if not best:      # vizinho fechado (contorno): abre o anel no ponto comum e emenda
                for j, b in enumerate(trajs):
                    if j == i or b[0] != b[-1]: continue
                    for ea in (0, -1):
                        k = next((k for k, q in enumerate(b[:-1]) if math.dist(q, a[ea]) < 1e-3), None)
                        if k is not None:
                            aa = a if ea == -1 else a[::-1]
                            trajs[j] = aa + b[k + 1:-1] + b[:k + 1]
                            del trajs[i]; mudou = True; break
                    if mudou: break
                if mudou: break
            if best:
                _, j, ea, eb = best
                b = trajs[j]
                aa = a if ea == -1 else a[::-1]           # aa termina no ponto comum
                bb = b if eb == 0 else b[::-1]            # bb comeca no ponto comum
                trajs[j] = aa + bb[1:]
                del trajs[i]; mudou = True; break
    return trajs


def _corte_json(pc, U):
    """(28/11, revisao geral 27/11 - corte) alem de contorno/internos/extras, exporta:
    'contorno_fechado' = contorno com o 1o ponto repetido no fim (polilinha FECHADA explicita para DXF/plotter);
    'trajetos_faca' = todas as linhas de corte unidas em caminhos continuos (cada corte interno curto, ex. 0,4 mm entre aba de po
    e Frente, sai emendado ao trecho de contorno em que encosta; nada de microcorte solto)."""
    from shapely.ops import linemerge
    from shapely.geometry import MultiLineString
    cont = [(R(x), R(y)) for x, y in U.exterior.coords[:-1]]
    internos = pc.internal_cuts()
    linhas = [LineString(list(U.exterior.coords))] + [LineString(s_) for s_ in internos if len(s_) >= 2]
    linhas += [LineString(list(e['pts']) + ([e['pts'][0]] if e.get('closed') else [])) for e in pc.extra_cuts if len(e['pts']) >= 2]
    rede = unary_union(linhas)
    m = linemerge(rede) if rede.geom_type != 'LineString' else rede
    trajs = [[(R(x), R(y)) for x, y in g.coords] for g in getattr(m, 'geoms', [m])]
    trajs = _emenda_curtos(trajs)   # (28/11, banca corte) trecho < 2 mm num no de 3+ linhas vira parte do vizinho (plotter: sem descida de 0,4 mm)
    soltos = [s_ for s_ in internos if LineString(s_).length < 1.0 and LineString(s_).distance(U.exterior) > 0.01]
    return {'contorno': cont, 'contorno_fechado': cont + [cont[0]], 'internos': internos, 'extras': pc.extra_cuts,
            'trajetos_faca': trajs, 'microcortes_soltos': soltos,
            'nota': 'trajetos_faca = rede de corte unida (contorno + internos + extras); use-a para DXF/plotter'}


def to_json(st, tests, tamanho):
    d = {'codigo': st.code, 'nome_pt': st.pt, 'nome_en': st.en, 'categoria': st.categoria, 'norma': st.norma,
         'unidade': 'mm', 'escala': '1:1', 'vista': 'lado externo (impresso) do papel; eixo Y para cima',
         'tamanho': tamanho, 'parametros': st.params, 'espessura_mm': st.t, 'material_sugerido': st.material,
         'variacoes': st.variacoes, 'montagem': st.montagem,
         'convencao_dobra': 'girar o painel em torno do eixo [p1->p2] (regra da mao direita) pelo angulo em graus, '
                            'no referencial plano do painel pai; angulo positivo dobra para longe de quem olha (impressao por fora); '
                            'angulo negativo dobra para o lado de quem olha',
         'pecas': [], 'teste_automatico': tests}
    if getattr(st, 'posicao_pecas', None): d['posicao_pecas'] = st.posicao_pecas   # (29/11 12h17, E0080) onde cada peca fica na caixa montada (estrutura de varias pecas)
    global _pieces_bounds_st
    _pieces_bounds_st = _pieces_bounds(st)
    for pc in st.pieces:
        U = pc.union()
        d['pecas'].append({
            'id': pc.id, 'nome_pt': pc.pt, 'nome_en': pc.en,
            'paineis': [{'id': p.id, 'nome_pt': p.pt, 'nome_en': p.en, 'papel': p.role, 'poligono': p.pts,
                         'pai': p.parent, 'dobra': ({'eixo': p.axis, 'angulo': p.angle} if p.axis else None),
                         **({'furos': _furos_painel(pc, p.poly)} if _furos_painel(pc, p.poly) else {})}   # (05/12 03h17, banca arte E0097) furo/fenda/respiro/dedo de TODO painel (tambem camadas internas sem arte) para o 3D
                        for p in pc.panels.values()],
            'corte': _corte_json(pc, U),
            'pontes': [{'id': v['id'], 'segmento': v['pts'], 'nota': v.get('nota', '')} for v in pc.vincos_extra if v.get('ponte')],
            **({'meio_corte_v': True, 'nota_vincos': 'papelao rigido: as linhas de dobra sao MEIO-CORTE EM V 90 graus pelo lado de dentro (mesa de corte com ferramenta V ou vincadeira de V com parada); faca de aco corta so o contorno'} if getattr(pc, 'meio_corte_v', False) else {}),
            **({'vinco_leve': True, 'nota_vincos': getattr(pc, 'vinco_leve')} if getattr(pc, 'vinco_leve', False) else {}),
            'vincos': [dict({'painel': pid, 'eixo': ax}, **({'reverso': True, 'nota': 'VINCO REVERSO: friso para o lado impresso (contra-faca invertida)'} if getattr(pc.panels.get(pid), 'reverso', False) else {}), **({'macio': True, 'nota': 'CURVA SUAVE: nao e vinco (nao desenhado na faca); so a faceta do 3D'} if getattr(pc.panels.get(pid), 'macio', False) else {}), **({'largo': True, 'nota': 'VINCO LARGO de 180 graus: regua de vinco larga / canal ~4 mm em onda E (2 mm em cartao); pre-dobrar'} if getattr(pc.panels.get(pid), 'vinco_largo', False) else {}), **({'meio_vinco': True, 'nota': 'MEIO VINCO (vinco leve): regua 0,1-0,2 mm mais baixa ou vinco de 1 pt; tracejado curto 1/1 na faca'} if getattr(pc.panels.get(pid), 'meio_vinco', False) else {}), **({'ponte': True, 'nota': 'PONTE: sem vinco e sem corte (nao desenhar como vinco)'} if pid in {v['id'] for v in pc.vincos_extra if v.get('ponte')} else {})) for pid, ax in pc.creases()],   # (08/12 01h17, banca vinco E0099) ponte marcada na lista de vincos
            'vincos_tracado': [{'painel': pid, 'segmento': ax} for pid, ax in pc.creases_drawn()],
            'cola': pc.glue,
            'caixa_montada_bbox': pc.box['bbox'],
            'arte': {'sangria_mm': SANGRIA, 'margem_seguranca_mm': SEGURANCA,
                     'faces': _art_faces(pc),
                     'sem_arte': [dict(n, tipo=n.get('tipo', 'proibido')) for n in pc.no_art],
                     'visivel_so_cor': [dict({'painel': k, 'nome_pt': pc.panels[k].pt, 'poligono': pc.panels[k].pts,
                                         'regra': 'visivel na caixa montada; aceita so cor/fundo continuo, sem logo nem texto'}, **getattr(pc, 'so_cor_info', {}).get(k, {})) for k in pc.so_cor],
                     'observacao': 'poligono_sangria = face + 3 mm (para sobre abas escondidas e corte; nao invade outra face nem area proibida de cola). '
                                   'area_segura = 3 mm para dentro. para_cima = direcao na faca plana (eixo Y PARA CIMA) que fica para cima com a caixa montada (faces lado=verso: com a caixa ABERTA, ver nota da face; no verso espelhar a imagem esquerda-direita em torno do eixo do para_cima). '
                                   'sem_arte.tipo: proibido = cola/visor (sem tinta, verniz ou laminacao); evitar_texto = coberto por outra aba/tampa ou sobre vinco de achatar (so cor); escondido_aceita_sangria = aba que fica escondida (pode receber a sangria da face vizinha). '
                                   'A arte nao registra na emenda da aba de cola (canto de tras): evitar desenho continuo atravessando a emenda.',
                     'svg': {'transformacao': 'x_svg = x - xmin + 10 ; y_svg = ymax - y + 10 (Y para baixo); no SVG o atributo data-para-cima ja vem com Y invertido',
                             'xmin_ymax': [R(_pieces_bounds_st[0]), R(_pieces_bounds_st[3])]}}})
    return d


CUT_RGB = '#E30613'; FOLD_RGB = '#009FE3'; GLUE_RGB = '#BFE6C8'; TXT_RGB = '#8A8A8A'; ART_RGB = '#ADADAD'


def _pieces_bounds(st):
    bs = [pc.bounds() for pc in st.pieces]
    return min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)


def _legend_lines(st, tamanho):
    med = tamanho.split('_')[0]
    L = ['Medida interna (C x L x A): %s mm' % med]
    if st.variacoes: L.append('Variacao: ' + ', '.join('%s=%s' % kv for kv in st.variacoes.items()))
    L += [
         'Material: %s (t = %g mm)' % (st.material, st.t),
         'Escala 1:1 - imprimir em 100%']
    import textwrap
    L = [w for s in L for w in (textwrap.wrap(s, 66, subsequent_indent='   ') or [''])]
    for pc in st.pieces:
        b = pc.bounds()
        L.append('%s: planificado %.1f x %.1f mm' % (pc.pt, b[2] - b[0], b[3] - b[1]))
        # (rodada 4, banca de corte) folha minima = planificado + sangria 3 mm + 5 mm de pinca/margem por lado
        fw, fh = sorted((b[2] - b[0] + 16, b[3] - b[1] + 16))
        fol = next((n for n, (a, c) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)),
                                          ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020)), ('chapa 1300 x 2500', (1300, 2500)))
                    if fw <= a and fh <= c), 'maior que 1300 x 2500: dividir em 2 pecas')
        L.append('   folha minima: %.0f x %.0f mm (%s)' % (fw, fh, fol))
    return L


def export_pdf(st, path, tamanho):
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    from reportlab.lib.colors import CMYKColor
    CUT = CMYKColor(0, 1, 1, 0); FOLD = CMYKColor(1, 0, 0, 0); GLUE = CMYKColor(0.28, 0, 0.32, 0)
    GLUEL = CMYKColor(0.6, 0, 0.6, 0.1); TXT = CMYKColor(0, 0, 0, 0.5); DIM = CMYKColor(0, 0, 0, 0.7)
    ART = CMYKColor(0, 0, 0, 0.32)
    bx0, by0, bx1, by1 = _pieces_bounds(st)
    ox, oy = 15 - bx0, 22 - by0
    PW = (bx1 - bx0) + 15 + 30 + 95; PH = max((by1 - by0) + 22 + 34, 175)
    c = canvas.Canvas(path, pagesize=(PW * mm, PH * mm))
    c.setTitle('%s %s %s mm - Molderto' % (st.code, st.pt, tamanho)); c.setAuthor('Molderto')
    P = lambda x, y: ((ox + x) * mm, (oy + y) * mm)
    LW = 0.2 * mm

    def path_(pts, closed=True):
        p = c.beginPath(); p.moveTo(*P(*pts[0]))
        for q in pts[1:]: p.lineTo(*P(*q))
        if closed: p.close()
        return p

    def layer(name):
        c._code.append('/OC /%s BDC' % name)

    def endlayer():
        c._code.append('EMC')

    def txt(s, x, y, size=7, rot=0, bold=False, col=TXT, center=True):
        c.saveState(); c.setFillColor(col); c.translate(*P(x, y)); c.rotate(rot)
        c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
        (c.drawCentredString if center else c.drawString)(0, -size * .35, s); c.restoreState()

    # --- camada Arte: moldura cinza clara da area util (segura) de cada face imprimivel
    layer('Arte')
    c.setStrokeColor(ART); c.setLineWidth(0.15 * mm); c.setDash(0.6 * mm, 0.9 * mm)
    for pc in st.pieces:
        for f in _art_faces(pc):
            if f.get('lado') == 'verso': continue
            c.drawPath(path_(f['area_segura']), stroke=1, fill=0)
            for h_ in f['area_segura_furos']: c.drawPath(path_(h_), stroke=1, fill=0)
            c.setDash(); c.setLineWidth(0.08 * mm); c.drawPath(path_(f['poligono_sangria']), stroke=1, fill=0)
            c.setLineWidth(0.15 * mm)
            if f['principal_logo']:
                pgl = Polygon(f['area_segura'], f['area_segura_furos'] or None).buffer(0)
                lpx, lpy = pgl.centroid.x + f['para_cima'][0] * 14, pgl.centroid.y + f['para_cima'][1] * 14
                if f.get('area_logo'):   # (rodada 8) faixa de logo declarada (ex.: parede com visor)
                    ce = Polygon(f['area_logo']).centroid; lpx, lpy = ce.x, ce.y
                elif not pgl.buffer(-4).contains(Point(lpx, lpy)):     # texto-guia nunca dentro de furo/recorte
                    rp = (pgl.buffer(-4) if not pgl.buffer(-4).is_empty else pgl).representative_point(); lpx, lpy = rp.x, rp.y
                txt('LOGO AQUI (face principal)', lpx, lpy, 5, col=ART,
                                                      rot=math.degrees(math.atan2(f['para_cima'][1], f['para_cima'][0])) - 90)
            # seta "para cima"
            pg = Polygon(f['area_segura']); cx, cy = pg.centroid.x, pg.centroid.y
            ux, uy = f['para_cima']; b = pg.bounds; ln = min(b[2] - b[0], b[3] - b[1]) * 0.18
            ln = max(4, min(ln, 12))
            sx, sy = cx - ux * (ln + 9), cy - uy * (ln + 9)   # desloca a seta para nao brigar com o nome
            sx, sy, ln = _seta_fora_furo(f, sx, sy, ux, uy, ln)
            c.setDash(); c.line(*P(sx, sy), *P(sx + ux * ln, sy + uy * ln))
            for sgn in (1, -1):
                a = math.atan2(uy, ux) + sgn * 2.6
                c.line(*P(sx + ux * ln, sy + uy * ln), *P(sx + ux * ln + 2 * math.cos(a), sy + uy * ln + 2 * math.sin(a)))
            c.setDash(0.6 * mm, 0.9 * mm)
    c.setDash()
    endlayer()
    # --- cola
    layer('Cola')
    for pc in st.pieces:
        for g in pc.glue:
            if g['lado'] == 'frente':
                c.setFillColor(GLUE); c.drawPath(path_(g['poly']), stroke=0, fill=1)
            else:
                c.setStrokeColor(GLUEL); c.setLineWidth(0.15 * mm); c.setDash(0.5 * mm, 0.7 * mm)
                for gq in getattr(Polygon(g['poly']).buffer(-0.8), 'geoms', [Polygon(g['poly']).buffer(-0.8)]):
                    if not gq.is_empty: c.drawPath(path_(gq.exterior.coords[:-1]), stroke=1, fill=0)
                c.setDash()
            if g.get('recebe'):
                c.setFillColor(GLUE); c.drawPath(path_(g['recebe']), stroke=0, fill=1)
    endlayer()
    # --- vinco
    _tem_v = any(getattr(pc, 'meio_corte_v', False) for pc in st.pieces)
    VCUT = CMYKColor(0, 0.5, 1, 0)
    layer('Vinco')
    c.setStrokeColor(FOLD); c.setLineWidth(LW); c.setDash(2 * mm, 1 * mm)
    for pc in st.pieces:
        if getattr(pc, 'meio_corte_v', False): continue   # (02/12 23h17, banca corte E0086) papelao rigido: V em camada propria
        for pid, ax in pc.creases_drawn():
            if getattr(st, 'camada_vinco_reverso', False) and getattr(pc.panels.get(pid), 'reverso', False): continue   # (03/12 0h17, banca E0092) reverso em camada propria
            _mv = getattr(pc.panels.get(pid), 'meio_vinco', False)   # (02/12 4h17, banca vinco E0091) meio vinco: tracejado curto 1/1 + rotulo
            if _mv: c.setDash(1 * mm, 1 * mm)
            if len(ax) > 2: c.drawPath(path_(ax, False), stroke=1, fill=0)   # (27/11) vinco curvo (polilinha)
            else: c.line(*P(*ax[0]), *P(*ax[-1]))
            if _mv: c.setDash(2 * mm, 1 * mm)
    c.setDash()
    for pc in st.pieces:
        for p in pc.panels.values():
            if getattr(p, 'meio_vinco', False) and p.axis:
                txt('MEIO VINCO', (p.axis[0][0] + p.axis[1][0]) / 2, (p.axis[0][1] + p.axis[1][1]) / 2 + 1.2, 5, 0, True, FOLD)
    for pc in st.pieces:   # (27/11 1h17) vinco reverso identificado na faca
        for p in pc.panels.values():
            if getattr(p, 'reverso', False) and p.axis and not getattr(st, 'camada_vinco_reverso', False):
                txt('VINCO REVERSO', (p.axis[0][0] + p.axis[1][0]) / 2, (p.axis[0][1] + p.axis[1][1]) / 2 + 1.2, 5, 0, True, FOLD)
    endlayer()
    _tem_rev = getattr(st, 'camada_vinco_reverso', False) and any(getattr(pc.panels.get(pid), 'reverso', False) for pc in st.pieces for pid, ax in pc.creases_drawn())
    if _tem_rev:   # (03/12 0h17, banca vinco/corte E0092) vinco REVERSO em camada propria, tracejado 2-1-0,5-1 (o rotulo vai para a camada Textos)
        layer('VincoReverso')
        c.setStrokeColor(FOLD); c.setLineWidth(LW); c.setDash([2 * mm, 1 * mm, 0.5 * mm, 1 * mm])
        for pc in st.pieces:
            for pid, ax in pc.creases_drawn():
                if not getattr(pc.panels.get(pid), 'reverso', False): continue
                if len(ax) > 2: c.drawPath(path_(ax, False), stroke=1, fill=0)
                else: c.line(*P(*ax[0]), *P(*ax[-1]))
        c.setDash()
        endlayer()
    if _tem_v:   # (02/12 23h17, banca corte E0086) meio-corte em V 90 graus (papelao rigido): NAO e fio de vinco
        layer('MeioCorteV')
        c.setStrokeColor(VCUT); c.setLineWidth(LW); c.setDash([3 * mm, 0.8 * mm, 0.6 * mm, 0.8 * mm])
        for pc in st.pieces:
            if not getattr(pc, 'meio_corte_v', False): continue
            for pid, ax in pc.creases_drawn(): c.line(*P(*ax[0]), *P(*ax[-1]))
        c.setDash()
        endlayer()
    # --- corte
    layer('Corte')
    c.setStrokeColor(CUT); c.setLineWidth(LW); c.setLineJoin(1); c.setLineCap(1)
    for pc in st.pieces:
        U = pc.union()
        c.drawPath(path_(list(U.exterior.coords[:-1])), stroke=1, fill=0)
        for s in pc.internal_cuts(): c.drawPath(path_(s, False), stroke=1, fill=0)
        for e in pc.extra_cuts:
            if e.get('tipo') == 'picote': continue   # (30/11 0h17, banca corte E0084 cupom) picote em camada propria
            c.drawPath(path_(e['pts'], e['closed']), stroke=1, fill=0)
    endlayer()
    _tem_picote = any(e.get('tipo') == 'picote' for pc in st.pieces for e in pc.extra_cuts)
    if _tem_picote:
        layer('Picote')
        c.setStrokeColor(CUT); c.setLineWidth(LW); c.setLineCap(0)
        for pc in st.pieces:
            for e in pc.extra_cuts:
                if e.get('tipo') == 'picote': c.drawPath(path_(e['pts'], e['closed']), stroke=1, fill=0)
        endlayer()
    # --- textos e cotas
    layer('Textos')
    for pc in st.pieces:
        for p in pc.panels.values():
            if getattr(p, 'sem_nome', False): continue   # (28/11 21h17) facetas de parede curva / dentes: sem nome na faca
            pg = p.poly; b = pg.bounds; w, h = b[2] - b[0], b[3] - b[1]
            q = pg.representative_point() if not pg.contains(pg.centroid) else pg.centroid
            if getattr(p, 'label_dy', 0): q = Point(q.x, q.y + p.label_dy)   # (27/11 0h17) nome do painel deslocado (nao cair em cima de fenda)
            if getattr(p, 'label_rel', None): q = Point(b[0] + p.label_rel[0], b[1] + p.label_rel[1])   # (12/12 3h17, banca arte E0025) ponto do nome medido do canto do painel
            if getattr(p, 'label_w', 0): w = p.label_w                       # largura livre para o nome (vao), em vez da largura do painel
            size = 8 if p.role == 'face' else 5.5
            lab = p.pt.upper() if p.role == 'face' else p.pt
            need = len(lab) * size * 0.2
            rot = 90 if (h > w * 1.3 and w < need + 2 and not getattr(p, 'label_norot', False)) else 0
            if (w if rot == 0 else h) < need * 0.8: size = max(3.5, size * (w if rot == 0 else h) / (need * 0.85))
            txt(lab, q.x, q.y, size, rot, bold=(p.role == 'face'))
        for g in pc.glue:
            if g.get('recebe'):
                q = Polygon(g['recebe']).representative_point(); txt('recebe cola', q.x, q.y, 3.6)
        b = pc.bounds()
        c.setStrokeColor(DIM); c.setLineWidth(0.1 * mm)
        yy = b[3] + 7
        for a, bb, s in pc.cotas_h:
            c.line(*P(a, yy), *P(bb, yy)); c.line(*P(a, yy - 1.5), *P(a, yy + 1.5)); c.line(*P(bb, yy - 1.5), *P(bb, yy + 1.5))
            txt(s, (a + bb) / 2, yy + 2.6, 5.5 if bb - a > 9 else 4, col=DIM)
        c.line(*P(b[0], yy + 9), *P(b[2], yy + 9)); c.line(*P(b[0], yy + 7.5), *P(b[0], yy + 10.5)); c.line(*P(b[2], yy + 7.5), *P(b[2], yy + 10.5))
        txt('%s - total %.1f mm' % (pc.pt, b[2] - b[0]), (b[0] + b[2]) / 2, yy + 11.6, 6, col=DIM)
        xx = b[2] + 7
        for a, bb, s in pc.cotas_v:
            c.line(*P(xx, a), *P(xx, bb)); c.line(*P(xx - 1.5, a), *P(xx + 1.5, a)); c.line(*P(xx - 1.5, bb), *P(xx + 1.5, bb))
            txt(s, xx + 2.6, (a + bb) / 2, 5.5 if bb - a > 9 else 4, 90, col=DIM)
        c.line(*P(xx + 9, b[1]), *P(xx + 9, b[3])); c.line(*P(xx + 7.5, b[1]), *P(xx + 10.5, b[1])); c.line(*P(xx + 7.5, b[3]), *P(xx + 10.5, b[3]))
        txt('total %.1f mm' % (b[3] - b[1]), xx + 11.6, (b[1] + b[3]) / 2, 6, 90, col=DIM)
    # legenda
    lx = bx1 + 34; ly = max(by1, by0 + 128) + 6
    K = CMYKColor(0, 0, 0, 0.9)
    txt('MOLDERTO  ' + st.code, lx, ly, 8, bold=True, col=DIM, center=False)
    txt(st.pt, lx, ly - 6, 10.5, bold=True, col=K, center=False)
    txt(st.en, lx, ly - 11, 7, col=DIM, center=False)
    y = ly - 18
    for s in _legend_lines(st, tamanho):
        txt(s, lx, y, 6.2, col=K, center=False); y -= 4.2
    y -= 3
    _tem_vinco = any(len(pc.creases_drawn()) for pc in st.pieces if not getattr(pc, 'meio_corte_v', False))
    _tem_v2 = any(getattr(pc, 'meio_corte_v', False) for pc in st.pieces)
    _tem_cola = any(pc.glue for pc in st.pieces)
    if _tem_rev:
        for pc in st.pieces:
            for p in pc.panels.values():
                if getattr(p, 'reverso', False) and p.axis:
                    txt('VINCO REVERSO', (p.axis[0][0] + p.axis[1][0]) / 2, (p.axis[0][1] + p.axis[1][1]) / 2 + 1.2, 5, 0, True, TXT)
    _itens = [('Corte', 'cut')] + ([('Picote (fio de picote 4x1)', 'perf')] if _tem_picote else []) + ([('Vinco (dobra)', 'fold')] if _tem_vinco else []) + ([('Vinco REVERSO (friso p/ o lado impresso)', 'foldrev')] if _tem_rev else []) + ([('Meio-corte em V 90 graus (lado de dentro, papelao rigido)', 'vcut')] if _tem_v2 else []) + \
             ([('Cola (lado impresso)', 'glue'), ('Cola no verso da aba', 'glueb')] if _tem_cola else []) + [('Arte: area segura, sangria e seta "para cima"', 'art')]   # (30/11 0h17) legenda so com o que existe na faca
    # (04/12 0h17) amostras da legenda em cor de REFERENCIA (nao tecnica): CAM/plotter que separa por cor nao
    # confunde a legenda com corte/vinco. Producao: so as camadas Corte/Vinco/VincoReverso/Picote/MeioCorteV.
    CUT_L = CMYKColor(0, 0.7, 0.7, 0.12); FOLD_L = CMYKColor(0.7, 0, 0, 0.12); VCUT_L = CMYKColor(0, 0.35, 0.7, 0.12)
    for name, kind in _itens:
        if kind == 'perf': c.setStrokeColor(CUT_L); c.setLineWidth(LW * 2); c.setDash(1.6 * mm, 0.4 * mm); c.line(*P(lx, y), *P(lx + 10, y)); c.setDash()
        elif kind == 'cut': c.setStrokeColor(CUT_L); c.setLineWidth(LW * 2); c.line(*P(lx, y), *P(lx + 10, y))
        elif kind == 'vcut': c.setStrokeColor(VCUT_L); c.setLineWidth(LW * 2); c.setDash([3 * mm, 0.8 * mm, 0.6 * mm, 0.8 * mm]); c.line(*P(lx, y), *P(lx + 10, y)); c.setDash()
        elif kind == 'foldrev': c.setStrokeColor(FOLD_L); c.setLineWidth(LW * 2); c.setDash([2 * mm, 1 * mm, 0.5 * mm, 1 * mm]); c.line(*P(lx, y), *P(lx + 10, y)); c.setDash()
        elif kind == 'fold': c.setStrokeColor(FOLD_L); c.setLineWidth(LW * 2); c.setDash(2 * mm, 1 * mm); c.line(*P(lx, y), *P(lx + 10, y)); c.setDash()
        elif kind == 'glue': c.setFillColor(GLUE); c.rect(*P(lx, y - 1.5), 10 * mm, 3 * mm, stroke=0, fill=1)
        elif kind == 'glueb': c.setStrokeColor(GLUEL); c.setLineWidth(0.15 * mm); c.setDash(0.5 * mm, 0.7 * mm); c.rect(*P(lx, y - 1.5), 10 * mm, 3 * mm, stroke=1, fill=0); c.setDash()
        else: c.setStrokeColor(ART); c.setLineWidth(0.15 * mm); c.setDash(0.6 * mm, 0.9 * mm); c.rect(*P(lx, y - 1.5), 10 * mm, 3 * mm, stroke=1, fill=0); c.setDash()
        txt(name, lx + 13, y, 6.2, col=K, center=False); y -= 5.2
    y -= 2
    txt('Montagem', lx, y, 7, bold=True, col=K, center=False); y -= 4.6
    for i, s in enumerate(st.montagem):
        words = ('%d. %s' % (i + 1, s)).split(); line = ''
        for w_ in words:
            if len(line) + len(w_) > 46:
                txt(line, lx, y, 5.6, col=K, center=False); y -= 3.5; line = '   ' + w_
            else: line = (line + ' ' + w_).strip() if line.strip() else (line + w_)
        txt(line, lx, y, 5.6, col=K, center=False); y -= 3.9
    txt('Vista externa (lado impresso). Cotas, nomes e legenda nao sao impressos na producao. Amostras da legenda em cor de referencia; faca = so camadas Corte e Vinco.', bx0, by0 - 12, 5.5, col=TXT, center=False)
    endlayer()
    c.save()
    _add_layers(path, ['Arte', 'Cola', 'Vinco'] + (['VincoReverso'] if _tem_rev else []) + (['MeioCorteV'] if any(getattr(pc, 'meio_corte_v', False) for pc in st.pieces) else []) + ['Corte'] + (['Picote'] if _tem_picote else []) + ['Textos'])
    return PW, PH


def _add_layers(path, names):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import DictionaryObject, ArrayObject, NameObject, TextStringObject
    rd = PdfReader(path); wr = PdfWriter(); wr.append(rd)
    refs = []
    props = DictionaryObject()
    for n in names:
        ocg = DictionaryObject({NameObject('/Type'): NameObject('/OCG'), NameObject('/Name'): TextStringObject(n)})
        ref = wr._add_object(ocg); refs.append(ref); props[NameObject('/' + n)] = ref
    for pg in wr.pages:
        res = pg['/Resources']
        res[NameObject('/Properties')] = props
    wr._root_object[NameObject('/OCProperties')] = DictionaryObject({
        NameObject('/OCGs'): ArrayObject(refs),
        NameObject('/D'): DictionaryObject({NameObject('/Order'): ArrayObject(refs), NameObject('/ON'): ArrayObject(refs)})})
    with open(path, 'wb') as f: wr.write(f)


def export_svg(st, path, tamanho):
    bx0, by0, bx1, by1 = _pieces_bounds(st)
    m = 10
    W = bx1 - bx0 + 2 * m; H = by1 - by0 + 2 * m
    X = lambda x: R(x - bx0 + m); Y = lambda y: R(by1 - y + m)
    d = lambda pts, closed: 'M' + ' L'.join('%g,%g' % (X(x), Y(y)) for x, y in pts) + (' Z' if closed else '')
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="%gmm" height="%gmm" viewBox="0 0 %g %g">' % (W, H, W, H),
         '<title>%s %s %s mm - Molderto (1:1)</title>' % (st.code, st.pt, tamanho),
         '<!-- corte: CMYK 0/100/100/0 0,2 mm | vinco: CMYK 100/0/0/0 0,2 mm tracejado | cola: verde claro. 1 unidade = 1 mm -->']
    o.append('<g id="arte" inkscape:groupmode="layer" inkscape:label="Arte" fill="none" stroke="%s" stroke-width="0.15" stroke-dasharray="0.6 0.9">' % ART_RGB)
    for pc in st.pieces:
        for f in _art_faces(pc):
            if f.get('lado') == 'verso': continue
            o.append('<path id="arte_%s_%s" data-para-cima="%g,%g" data-principal="%s" d="%s"/>' % (pc.id, f['painel'], f['para_cima'][0], -f['para_cima'][1], int(f['principal_logo']), d(f['area_segura'], True) + ''.join(' ' + d(h_, True) for h_ in f['area_segura_furos'])))
            o.append('<path id="sangria_%s_%s" stroke-dasharray="none" stroke-width="0.1" d="%s"/>' % (pc.id, f['painel'], d(f['poligono_sangria'], True)))
            pg = Polygon(f['area_segura']); cx, cy = pg.centroid.x, pg.centroid.y; ux, uy = f['para_cima']; b = pg.bounds
            ln = max(4, min(min(b[2] - b[0], b[3] - b[1]) * 0.18, 12)); sx, sy = cx - ux * (ln + 9), cy - uy * (ln + 9)
            sx, sy, ln = _seta_fora_furo(f, sx, sy, ux, uy, ln)
            ar = [(sx, sy), (sx + ux * ln, sy + uy * ln)]
            for sgn in (1, -1):
                a_ = math.atan2(uy, ux) + sgn * 2.6
                ar += [(sx + ux * ln + 2 * math.cos(a_), sy + uy * ln + 2 * math.sin(a_)), (sx + ux * ln, sy + uy * ln)]
            o.append('<path id="seta_%s_%s" stroke-dasharray="none" d="%s"/>' % (pc.id, f['painel'], d(ar, False)))
    o.append('</g>')
    o.append('<g id="cola" inkscape:groupmode="layer" inkscape:label="Cola" fill="%s" stroke="none">' % GLUE_RGB)
    for pc in st.pieces:
        for g in pc.glue:
            if g['lado'] == 'frente': o.append('<path d="%s"/>' % d(g['poly'], True))
            else: o.append('<path fill="none" stroke="#5DB579" stroke-width="0.15" stroke-dasharray="0.5 0.7" d="%s"/>' % d(g['poly'], True))
            if g.get('recebe'): o.append('<path d="%s"/>' % d(g['recebe'], True))
    o.append('</g>')
    o.append('<g id="vinco" inkscape:groupmode="layer" inkscape:label="Vinco" fill="none" stroke="%s" stroke-width="0.2" stroke-dasharray="2 1">' % FOLD_RGB)
    for pc in st.pieces:
        if getattr(pc, 'meio_corte_v', False): continue
        for k_, (pid, ax) in enumerate(pc.creases_drawn()):
            if getattr(st, 'camada_vinco_reverso', False) and getattr(pc.panels.get(pid), 'reverso', False): continue   # (03/12 0h17, E0092) camada propria abaixo
            if getattr(pc.panels.get(pid), 'meio_vinco', False): o.append('<path id="meiovinco_%s_%s_%d" stroke-dasharray="1 1" d="%s"/>' % (pc.id, pid, k_, d(ax, False)))   # (02/12 4h17, E0091)
            else: o.append('<path id="vinco_%s_%s_%d" d="%s"/>' % (pc.id, pid, k_, d(ax, False)))
    o.append('</g>')
    if getattr(st, 'camada_vinco_reverso', False):   # (03/12 0h17, banca vinco/corte E0092) vinco REVERSO: camada propria, tracejado 2-1-0,5-1
        _rv = [(pc, pid, k_, ax) for pc in st.pieces if not getattr(pc, 'meio_corte_v', False) for k_, (pid, ax) in enumerate(pc.creases_drawn()) if getattr(pc.panels.get(pid), 'reverso', False)]
        if _rv:
            o.append('<g id="vinco_reverso" inkscape:groupmode="layer" inkscape:label="Vinco reverso (friso para o lado impresso)" fill="none" stroke="%s" stroke-width="0.2" stroke-dasharray="2 1 0.5 1">' % FOLD_RGB)
            for pc, pid, k_, ax in _rv: o.append('<path id="vincorev_%s_%s_%d" d="%s"/>' % (pc.id, pid, k_, d(ax, False)))
            o.append('</g>')
    if any(getattr(pc, 'meio_corte_v', False) for pc in st.pieces):   # (02/12 23h17, banca corte E0086) camada propria do V
        o.append('<g id="meio_corte_v" inkscape:groupmode="layer" inkscape:label="Meio-corte V" fill="none" stroke="#F39200" stroke-width="0.2" stroke-dasharray="3 0.8 0.6 0.8">')
        for pc in st.pieces:
            if not getattr(pc, 'meio_corte_v', False): continue
            for k_, (pid, ax) in enumerate(pc.creases_drawn()): o.append('<path id="v_%s_%s_%d" d="%s"/>' % (pc.id, pid, k_, d(ax, False)))
        o.append('</g>')
    o.append('<g id="corte" inkscape:groupmode="layer" inkscape:label="Corte" fill="none" stroke="%s" stroke-width="0.2" stroke-linejoin="round" stroke-linecap="round">' % CUT_RGB)
    for pc in st.pieces:
        U = pc.union()
        # (12/12 0h17, banca corte E0113) ordem de plotter: cortes internos (visor, furos, fendas) ANTES do contorno (a peca nao solta antes da hora)
        for s in pc.internal_cuts(): o.append('<path d="%s"/>' % d(s, False))
        for e in pc.extra_cuts:
            if e.get('tipo') == 'picote': continue
            o.append('<path d="%s"/>' % d(e['pts'], e['closed']))
        o.append('<path id="contorno_%s" d="%s"/>' % (pc.id, d(list(U.exterior.coords[:-1]), True)))
    o.append('</g>')
    _pic = [(pc, e) for pc in st.pieces for e in pc.extra_cuts if e.get('tipo') == 'picote']
    if _pic:   # (30/11 0h17, banca corte E0084 cupom) camada propria: o faquista monta 1 fio de picote, nao tracos soltos
        o.append('<g id="picote" inkscape:groupmode="layer" inkscape:label="Picote" fill="none" stroke="%s" stroke-width="0.2" stroke-linecap="butt">' % CUT_RGB)
        for k_, (pc, e) in enumerate(_pic): o.append('<path id="picote_%s_%d" d="%s"/>' % (pc.id, k_, d(e['pts'], e['closed'])))
        o.append('</g>')
    o.append('<g id="textos" inkscape:groupmode="layer" inkscape:label="Textos" fill="%s" font-family="Helvetica,Arial,sans-serif" text-anchor="middle">' % TXT_RGB)
    for pc in st.pieces:
        for p in pc.panels.values():
            if getattr(p, 'sem_nome', False): continue
            pg = p.poly; q = pg.centroid if pg.contains(pg.centroid) else pg.representative_point()
            if getattr(p, 'label_dy', 0): q = Point(q.x, q.y + p.label_dy)
            b = pg.bounds; w = b[2] - b[0]; h = b[3] - b[1]
            if getattr(p, 'label_rel', None): q = Point(b[0] + p.label_rel[0], b[1] + p.label_rel[1])
            if getattr(p, 'label_w', 0): w = p.label_w
            size = 3 if p.role == 'face' else 2
            need = len(p.pt) * size * 0.55
            rot = -90 if (h > w * 1.3 and w < need + 2 and not getattr(p, 'label_norot', False)) else 0
            if (w if rot == 0 else h) < need: size = max(1.2, size * (w if rot == 0 else h) / (need * 1.05))
            o.append('<text x="%g" y="%g" font-size="%g" transform="rotate(%d %g %g)">%s</text>' % (X(q.x), Y(q.y) + size * .35, R(size), rot, X(q.x), Y(q.y), p.pt))
    o.append('</g></svg>')
    open(path, 'w', encoding='utf-8').write('\n'.join(o))



def _seta_fora_furo(f, sx, sy, ux, uy, ln):
    """(05/12 00h17, banca corte/arte E0008/E0010 visor) seta "para cima" que cairia dentro de um furo (visor) vai para a
    ponta da faixa da logo (area_logo); sem furo no caminho, nada muda."""
    furos = [Polygon(h_).buffer(2.0) for h_ in f.get('area_segura_furos') or []]
    pg_ = Polygon(f['poligono']).buffer(0)   # (15/12 01h17, E0128) face baixa (topo/base de poucos mm): a seta que cairia FORA da face vai para o lado do nome, dentro dela
    if not pg_.buffer(0.01).contains(LineString([(sx, sy), (sx + ux * ln, sy + uy * ln)])):
        ce_ = pg_.centroid; hs_ = [(x - ce_.x) * ux + (y - ce_.y) * uy for x, y in pg_.exterior.coords]; l2_ = max(2.5, min(ln, max(hs_) - min(hs_) - 4.0))
        for of_ in (24.0, -24.0, 18.0, -18.0, 12.0, -12.0):
            qx, qy = ce_.x - uy * of_ - ux * l2_ / 2, ce_.y + ux * of_ - uy * l2_ / 2; sg_ = LineString([(qx, qy), (qx + ux * l2_, qy + uy * l2_)])
            if pg_.buffer(-1.0).contains(sg_) and not any(h_.intersects(sg_) for h_ in furos): return qx, qy, l2_
    if not furos or not f.get('area_logo'): return sx, sy, ln
    seg = LineString([(sx, sy), (sx + ux * ln, sy + uy * ln)])
    if not any(h_.intersects(seg) for h_ in furos): return sx, sy, ln
    al = Polygon(f['area_logo']); px, py = -uy, ux
    ce = al.centroid
    # meia largura da faixa na direcao perpendicular ao para_cima, meia altura na direcao do para_cima
    xs = [(x - ce.x) * px + (y - ce.y) * py for x, y in al.exterior.coords]
    hs = [(x - ce.x) * ux + (y - ce.y) * uy for x, y in al.exterior.coords]
    ln2 = max(4.0, min(ln, (max(hs) - min(hs)) - 4.0))
    off = max(xs) - 6.0
    return ce.x + px * off - ux * ln2 / 2, ce.y + py * off - uy * ln2 / 2, ln2

def export_all(st, outdir, tamanho, dpi=150):
    os.makedirs(outdir, exist_ok=True)
    st.layout()
    tests = run_tests(st)
    for pc in st.pieces:      # (28/11, revisao geral) face principal: area_logo existe e fica dentro da area segura
        r = tests['pecas'][pc.id]
        for f in _art_faces(pc):
            if not f['principal_logo']: continue
            ok = bool(f['area_logo'])
            if ok:
                sp = Polygon(f['area_segura'], f['area_segura_furos']).buffer(0.05)
                ok = sp.contains(Polygon(f['area_logo']))
            r['6_area_logo_principal'] = ok
            if not ok:
                r['falhas'].append('area_logo da face principal %s nula ou fora da area segura' % f['painel']); tests['ok'] = False
    base = os.path.join(outdir, '%s_%s_%s' % (st.code, st.slug, tamanho))
    export_pdf(st, base + '.pdf', tamanho)
    export_svg(st, base + '.svg', tamanho)
    subprocess.run(['pdftoppm', '-png', '-r', str(dpi), '-singlefile', base + '.pdf', base], check=True)
    json.dump(to_json(st, tests, tamanho), open(base + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return tests, base


def cli(build, defaults, code_slug, sizes, extra=None):
    """Uso: python E0NNN_x.py [C L A [t]] [--out pasta] [--var chave=valor ...]. Sem medidas gera P, M e G."""
    import sys
    a = sys.argv[1:]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exemplos')
    var = {}
    nums = []
    i = 0
    while i < len(a):
        if a[i] == '--out': out = a[i + 1]; i += 2
        elif a[i] == '--var': k, v = a[i + 1].split('=', 1); var[k] = v; i += 2
        else: nums.append(float(a[i])); i += 1
    jobs = [tuple(nums)] if len(nums) >= 3 else sizes
    ok = True
    for j in jobs:
        st = build(*j, **var)
        tam = '%gx%gx%g' % tuple(j[:3])
        if var: tam += '_' + '_'.join('%s-%s' % kv for kv in sorted(var.items()))
        tests, base = export_all(st, out, tam)
        fl = [f for r in tests['pecas'].values() for f in r['falhas']]
        err = max(r['5_erro_montagem_mm'] for r in tests['pecas'].values())
        print('%s %s  teste=%s  erro_montagem=%.2f mm (tol %.2f)  %s' % (st.code, tam, 'OK' if tests['ok'] else 'FALHOU', err, tests['tolerancia_mm'], '; '.join(fl)))
        ok = ok and tests['ok']
    return ok
