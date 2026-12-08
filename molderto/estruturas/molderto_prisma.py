# -*- coding: utf-8 -*-
"""MOLDERTO (rodada 7) - caixa prisma de base poligonal convexa com tampa encaixada nas duas pontas
(hexagonal, octogonal, triangular/fatia...). Corpo de N paredes colado + tampa (com lingueta) + abas de po.

Convencoes: Pin = vertices INTERNOS da base, vista DE CIMA, sentido anti-horario, mm. As paredes saem na faca da
esquerda para a direita a partir da aresta k0 (a emenda/aba de cola fica no vertice k0).
Vinco a vinco = poligono interno + t/2 para fora (mesma regra 'interna + t' das caixas retangulares).
Altura vinco a vinco (tampa a tampa) = A + 2t (abas de po vincam 1t abaixo da tampa, como na E0002).
Tampa: arestas laterais recuadas e = t/2 + folga, aresta da lingueta recuada t (assenta por dentro da parede),
chanfro de entrada H1 junto do vinco. Abas de po: celula da aresta (pontos mais perto dela que das outras),
afastada 'g' das vizinhas e t + 1 da parede da lingueta (a lingueta desce entre a aba e a parede)."""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from molderto import R, fillet, FOLGA
from molderto_pecas import cola_recuada, H1

GAP = 0.8   # folga entre abas de po vizinhas (cada lado da bissetriz)


def _ext(Pin, t):
    g = Polygon(Pin).buffer(t / 2, join_style=2, mitre_limit=10)
    pts = list(g.exterior.coords)[:-1]
    # reordenar para casar com Pin (vertice mais perto de Pin[0]) e garantir anti-horario
    if not Polygon(pts).exterior.is_ccw: pts = pts[::-1]
    i0 = min(range(len(pts)), key=lambda i: math.dist(pts[i], Pin[0]))
    pts = pts[i0:] + pts[:i0]
    assert len(pts) == len(Pin), 'poligono com vertices demais depois do offset'
    return [np.array(p, float) for p in pts]


def _frame(P, i):
    a, b = P[i], P[(i + 1) % len(P)]
    u = (b - a) / np.linalg.norm(b - a); w = np.array([-u[1], u[0]])
    return a, u, w


def _loc(P, i, Q):
    a, u, w = _frame(P, i)
    return (float((Q - a) @ u), float((Q - a) @ w))


def _halfplane_local(P, i, j, off):
    """Semiplano (no referencial da aresta i) dos pontos a distancia >= off da reta da aresta j (lado de dentro)."""
    a, u, w = _frame(P, i); aj, uj, wj = _frame(P, j)
    big = 1e4
    # reta j em coordenadas locais de i: pontos Q com (Q - aj).wj = off
    p0 = aj + wj * off
    d0 = np.array([(p0 - a) @ u, (p0 - a) @ w]); dj = np.array([uj @ u, uj @ w]); nj = np.array([wj @ u, wj @ w])
    c = [d0 - dj * big, d0 + dj * big, d0 + dj * big + nj * big, d0 - dj * big + nj * big]
    return Polygon([tuple(x) for x in c])


def prisma(pc, Pin, A, t, k0, hinge, tuck, fecho='reta', nomes=None, principal=None, Tk=None, Dmax=None, Amin=300.0):
    """Monta a peca. hinge/tuck = indice da aresta da tampa (vinco) e da parede onde entra a lingueta (topo).
    fecho='reta' (tampa de baixo na mesma parede) | 'reversa' (tampa de baixo na parede da lingueta de cima)."""
    N = len(Pin)
    P = _ext(Pin, t)
    s = [float(np.linalg.norm(P[(i + 1) % N] - P[i])) for i in range(N)]
    H = R(A + 2 * t)
    e = R(t / 2 + FOLGA)
    order = [(k0 + j) % N for j in range(N)]
    xs = [0.0]
    for i in order: xs.append(R(xs[-1] + s[i]))
    X = {i: xs[j] for j, i in enumerate(order)}
    bh, bt = (hinge, tuck) if fecho == 'reta' else (tuck, hinge)
    full_top = {hinge, tuck}; full_bot = {bh, bt}
    bot = {i: (0.0 if i in full_bot else R(t)) for i in range(N)}
    top = {i: (H if i in full_top else R(H - t)) for i in range(N)}
    nm = nomes or {i: ('Parede %d' % (j + 1), 'Wall %d' % (j + 1)) for j, i in enumerate(order)}
    ids = {i: 'P%d' % (j + 1) for j, i in enumerate(order)}
    prev = None
    for j, i in enumerate(order):
        ax = None
        if prev is not None:
            ax = [(X[i], max(bot[i], bot[prev])), (X[i], min(top[i], top[prev]))]
        ang = 180 - math.degrees(math.acos(float(np.clip((P[i - 1] - P[i]) @ (P[(i + 1) % N] - P[i]) / (np.linalg.norm(P[i - 1] - P[i]) * np.linalg.norm(P[(i + 1) % N] - P[i])), -1, 1))))
        pc.add(ids[i], nm[i][0], nm[i][1], 'face', [(X[i], bot[i]), (X[i] + s[i], bot[i]), (X[i] + s[i], top[i]), (X[i], top[i])],
               ids[prev] if prev is not None else None, ax, R(ang))
        prev = i
    # ---- aba de cola: na borda esquerda da 1a parede, gruda por dentro da ultima
    last = order[-1]; first = order[0]
    angk = 180 - math.degrees(math.acos(float(np.clip((P[k0 - 1] - P[k0]) @ (P[(k0 + 1) % N] - P[k0]) / (np.linalg.norm(P[k0 - 1] - P[k0]) * np.linalg.norm(P[(k0 + 1) % N] - P[k0])), -1, 1))))
    G = R(max(8, min(15, 0.45 * min(s[last], s[first]))))
    # (28/11 14h17, banca corte E0064) aba de cola 2 mm longe das pontas (vinco da aba de po vizinha) e chanfro de 35 graus (antes 1 mm / ~15 graus)
    yb = max(bot[first], bot[last]) + 2.0; yt = min(top[first], top[last]) - 2.0
    ch = R(min(G * math.tan(math.radians(35)), (yt - yb) / 4))
    gp = [(0, yb), (-G, yb + ch), (-G, yt - ch), (0, yt)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, ids[first], [(0, yb), (0, yt)], R(angk))
    gc = cola_recuada(gp, [(0, yb), (0, yt)])
    pc.glue.append({'panel': 'COLA', 'target': ids[last], 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba (sem tinta, verniz ou laminacao); gruda por dentro da %s' % nm[last][0]})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    inr = Polygon(Pin).area / (Polygon(Pin).length / 2)        # raio inscrito medio (escala da caixa)
    Tk = Tk or R(max(10, min(20, 0.7 * inr + 5, A * 0.45)))
    info = {'H': H, 'e': e, 'Tk': Tk, 's': s, 'xs': xs, 'G': G, 'ids': ids, 'X': X, 'P': P}
    for end, (h, k) in (('C', (hinge, tuck)), ('B', (bh, bt))):
        dr = 1 if end == 'C' else -1
        yL = H if end == 'C' else 0.0
        _fecho(pc, P, X, ids, nm, h, k, yL, dr, t, e, Tk, end, Dmax, k0, Amin)   # (08/12 02h17, banca E0100) Amin opcional
    # ---- caixa montada (referencial da faca: 1a parede em z = 0, caixa atras, z < 0)
    a0, u0, w0 = _frame(P, first)
    to3 = lambda Q, y: (R((Q - a0) @ u0), y, R(-((Q - a0) @ w0)))
    planos = {}; faces = {}
    for i in range(N):
        a, u, w = _frame(P, i)
        n2 = -w   # normal para fora no plano de cima
        n3 = (float(n2 @ u0), 0.0, float(-(n2 @ w0)))
        p3 = np.array(to3(a, 0.0))
        planos['W%d' % i] = (tuple(R(c) for c in n3), R(float(np.array(n3) @ p3)))
        b = P[(i + 1) % N]
        faces['W%d' % i] = [to3(a, 0.0), to3(b, 0.0), to3(b, H), to3(a, H)]
    planos['topo'] = ((0.0, 1.0, 0.0), H); planos['base'] = ((0.0, -1.0, 0.0), 0.0)
    faces['topo'] = [to3(Q, H) for Q in P]; faces['base'] = [to3(Q, 0.0) for Q in P]
    pts3 = np.array([p for f in faces.values() for p in f])
    pc.box = {'bbox': tuple(R(v) for v in (pts3[:, 0].min(), pts3[:, 0].max(), 0, H, pts3[:, 2].min(), pts3[:, 2].max())),
              'faces': [], 'planos3d': planos, 'faces3d': faces}
    # ---- arte
    fr = principal if principal is not None else tuck
    af, uf, wf = _frame(P, fr)
    back = (float(wf @ u0), 0.0, float(-(wf @ w0)))          # horizontal, da frente para tras
    for i in order:
        pc.art.append({'panel': ids[i], 'up3d': (0, 1, 0), 'principal': i == fr})
    pc.art.append({'panel': 'TC', 'up3d': back, 'nota': 'texto de pe para quem olha a caixa pela %s' % nm[fr][0]})
    pc.art.append({'panel': 'TB', 'up3d': tuple(-c for c in back), 'nota': 'fundo: texto de pe com a caixa tombada para tras (frente para cima)'})
    pc.checks.append(('perimetro vinco a vinco = perimetro interno + offset t/2', xs[-1], Polygon([tuple(p) for p in P]).length, 0.05))
    pc.checks.append(('altura vinco a vinco (tampa a tampa) = A + 2t', H, A + 2 * t, 0.01))
    pc.cotas_h = [(-G, 0, '%.1f' % G)] + [(xs[j], xs[j + 1], '%.1f' % s[i]) for j, i in enumerate(order)]   # (rodada 8) cotas com 1 casa
    pc.cotas_v = [(0, H, '%.1f' % H)]
    info['hinge'], info['tuck'], info['fecho'], info['N'] = hinge, tuck, fecho, N
    return info


def _fecho(pc, P, X, ids, nm, h, k, yL, dr, t, e, Tk, end, Dmax, k0, Amin=300.0):
    N = len(P)
    Y = lambda v: R(yL + dr * v)
    # ---- tampa (no referencial da aresta h)
    sh = float(np.linalg.norm(P[(h + 1) % N] - P[h]))
    loc = Polygon([_loc(P, h, Q) for Q in P])
    def _mk_lid(com_emenda):
        lid = loc
        seam = {k0, (k0 - 1) % N} if com_emenda else set()
        for j in range(N):
            if j == h: continue
            off = t if j == k else e
            if seam == {k, j}: off = R(e + t)   # (banca r7) lingueta que desce ao lado da emenda: a aba de cola (t) fica ali por dentro
            lid = lid.intersection(_halfplane_local(P, h, j, off))
        # chanfro de entrada H1 so nos cantos da tampa >= 90 graus (banca r7: no canto agudo o casco convexo apagava o recuo)
        from shapely.geometry import MultiPoint
        def _ang(v):
            a_, b_ = P[v - 1] - P[v], P[(v + 1) % N] - P[v]
            return math.degrees(math.acos(float(np.clip(a_ @ b_ / (np.linalg.norm(a_) * np.linalg.norm(b_)), -1, 1))))
        base_pts = [c for c in lid.exterior.coords if abs(c[1]) < 1e-3]
        band = lid.intersection(sbox(-1e4, -1, 1e4, H1)).exterior.coords
        for corner, v, side in (((0.0, 0.0), h, 0), ((sh, 0.0), (h + 1) % N, 1)):
            if _ang(v) < 90: continue
            pts_h1 = [c for c in band if abs(c[1] - H1) < 1e-6]
            if not pts_h1 or not base_pts: continue
            pb = min(base_pts, key=lambda c: c[0]) if side == 0 else max(base_pts, key=lambda c: c[0])
            ph = min(pts_h1, key=lambda c: c[0]) if side == 0 else max(pts_h1, key=lambda c: c[0])
            lid = lid.union(MultiPoint([corner, pb, ph]).convex_hull).buffer(0.0005, join_style=2).buffer(-0.0005, join_style=2).simplify(0.001)
        hp_k = _halfplane_local(P, h, k, t)
        res = lid.intersection(hp_k).buffer(0)
        if res.is_empty or res.area < 0.9 * lid.area:   # (rodada 8) robustez numerica do GEOS (pentagono reverso dava tampa vazia)
            import shapely
            res = shapely.set_precision(lid, 1e-6).intersection(shapely.set_precision(hp_k, 1e-6)).buffer(0)
        assert not res.is_empty and res.area >= 0.9 * lid.area, 'tampa: falha geometrica no recorte da lingueta'
        return res
    lid = _mk_lid(True)
    lid_cover = _mk_lid(False)   # sem o recuo extra da emenda: so para o teste de cobertura (folga proposital)
    bx = sorted(c[0] for c in lid.exterior.coords if abs(c[1]) < 1e-3)   # (rodada 8) tolerancia 1e-3 (pentagono reverso perdia o vertice por arredondamento)
    c0, c1 = bx[0], bx[-1]
    lpts = list(lid.exterior.coords)[:-1]
    if not Polygon(lpts).exterior.is_ccw: lpts = lpts[::-1]
    i0 = min(range(len(lpts)), key=lambda i: math.dist(lpts[i], (c0, 0)))
    lpts = lpts[i0:] + lpts[:i0]
    M = lambda pts: [(R(X[h] + u), Y(v)) for u, v in pts]
    tid = 'T' + end
    pc.add(tid, 'Tampa' if end == 'C' else 'Fundo (tampa de baixo)', 'Lid' if end == 'C' else 'Bottom lid', 'face', M(lpts), ids[h],
           [(R(X[h] + c0), yL), (R(X[h] + c1), yL)], 90)
    # ---- lingueta na aresta da tampa que encosta na parede k (reta j=k recuada t)
    ak, uk, wk = _frame(P, k)
    a, u, w = _frame(P, h)
    p0 = ak + wk * t
    d0 = np.array([(p0 - a) @ u, (p0 - a) @ w]); dk = np.array([uk @ u, uk @ w]); nk = np.array([wk @ u, wk @ w])
    ln = LineString([tuple(d0 - dk * 1e4), tuple(d0 + dk * 1e4)])
    cs = [c for c in lpts if abs(float((np.array(c) - d0) @ nk)) < 1e-4]     # vertices da tampa sobre a linha da lingueta
    proj = sorted(((np.array(c) - d0) @ dk, c) for c in cs)
    q0 = np.array(proj[0][1], float); q1 = np.array(proj[-1][1], float)
    # (banca r7) ponta aguda: a lingueta comeca d mm atras do canto (ponta >= 1,5 mm da face interna da parede vizinha)
    def _angv(v):
        a_, b_ = P[v - 1] - P[v], P[(v + 1) % N] - P[v]
        return math.degrees(math.acos(float(np.clip(a_ @ b_ / (np.linalg.norm(a_) * np.linalg.norm(b_)), -1, 1))))
    for v, sgn in ((k, 1), ((k + 1) % N, -1)):
        av = _angv(v)
        if av < 80:
            d_ = (t / 2 + FOLGA + 1.5) / math.sin(math.radians(av))
            if sgn == 1: q0 = q0 + dk * d_
            else: q1 = q1 - dk * d_
    Lk = float(np.linalg.norm(q1 - q0))
    # (r7) inserir as pontas do vinco da lingueta como vertices da tampa (sem isso o arredondamento separa as pecas)
    qq = [tuple(q0), tuple(q1)]
    lpts = [next((q for q in qq if math.dist(q, p) < 1e-4), p) for p in lpts]
    lp2 = []
    for a_i in range(len(lpts)):
        A_ = np.array(lpts[a_i]); B_ = np.array(lpts[(a_i + 1) % len(lpts)])
        lp2.append(tuple(A_))
        ab = B_ - A_; L2 = float(ab @ ab)
        ins = []
        for q in qq:
            tq = float((np.array(q) - A_) @ ab) / L2 if L2 > 0 else -1
            if 1e-6 < tq < 1 - 1e-6 and np.linalg.norm(A_ + ab * tq - np.array(q)) < 1e-4: ins.append((tq, q))
        lp2 += [q for _, q in sorted(ins)]
    lp2 = [p for i_, p in enumerate(lp2) if math.dist(p, lp2[i_ - 1]) > 1e-4]
    _sq = LineString(qq)
    lp2 = [p for p in lp2 if p in qq or _sq.distance(Point(p)) > 1e-3]
    pc.panels[tid].pts = [(R(x), R(y)) for x, y in M(lp2)]
    if lid_cover.symmetric_difference(lid).area > 0.01:
        pc.panels[tid].cover = [(R(x), R(y)) for x, y in M(list(lid_cover.exterior.coords)[:-1])]
    out = -nk                                     # para fora da tampa
    rk = min(0.6 * Tk, Lk * 0.2)
    tk = [tuple(q0), tuple(q1), tuple(q1 - dk * 1.0 + out * Tk), tuple(q0 + dk * 1.0 + out * Tk)]
    tk = fillet(tk, {2: rk, 3: rk})
    pc.add('LG' + end, 'Lingueta', 'Tuck flap', 'tuck', M(tk), tid, [M([tuple(q0)])[0], M([tuple(q1)])[0]], 90)
    pc.no_art.append({'poly': M(tk), 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    # ---- abas de po nas outras paredes (vincam 1t abaixo da tampa)
    yD = R(yL - dr * t)
    for i in range(N):
        if i in (h, k): continue
        si = float(np.linalg.norm(P[(i + 1) % N] - P[i]))
        cell = Polygon([_loc(P, i, Q) for Q in P])
        for j in range(N):
            if j == i: continue
            off = (t + 1.0) if j == k else GAP
            # pontos mais perto da aresta i que da j (+ folga): (Q-aj).wj - (Q-ai).wi >= off
            aj, uj, wj = _frame(P, j); ai, ui, wi = _frame(P, i)
            # em coordenadas locais (x, y) de i: Q = ai + x ui + y wi
            A_ = np.array([ui @ wj, wi @ wj - 1.0]); c_ = float((aj - ai) @ wj) + off
            # A_.(x,y) >= c_
            nrm = np.linalg.norm(A_)
            if nrm < 1e-9: continue
            n_ = A_ / nrm; c2 = c_ / nrm
            dd = np.array([-n_[1], n_[0]]); p0 = n_ * c2
            cell = cell.intersection(Polygon([tuple(p0 - dd * 1e4), tuple(p0 + dd * 1e4), tuple(p0 + dd * 1e4 + n_ * 1e4), tuple(p0 - dd * 1e4 + n_ * 1e4)]))
        # (rodada 7) aba de po vizinha da parede da tampa: na faca a borda da aba nunca corre paralela a borda da tampa
        # (canal < 2 mm). Cunha em V >= 20 graus, pe da aba 1,5 mm depois do vertice (banca r7).
        for jn, lado in (((i - 1) % N, 0), ((i + 1) % N, 1)):
            if jn != h or cell.is_empty: continue
            if {i, jn} == {k0, (k0 - 1) % N}: continue   # vizinhas so no 3D (do outro lado da emenda): na faca nao se encostam
            va = P[jn] - P[i] if lado == 0 else P[(i + 2) % N] - P[(i + 1) % N]
            ub_ = P[(i + 1) % N] - P[i]
            vv = (P[i - 1] - P[i]) if lado == 0 else (P[(i + 2) % N] - P[(i + 1) % N])
            vb = (P[(i + 1) % N] - P[i]) if lado == 0 else (P[i] - P[(i + 1) % N])
            interior = math.degrees(math.acos(float(np.clip(vv @ vb / (np.linalg.norm(vv) * np.linalg.norm(vb)), -1, 1))))
            lid_ang = 180 - interior
            bis = interior / 2
            gam = math.radians(max(5.0, min(bis, lid_ang - 20.0)))
            bx = [c[0] for c in cell.exterior.coords if abs(c[1]) < 1e-6]
            if lado == 0:
                p0 = np.array([min(bx) + 1.5, 0.0]); dd = np.array([math.cos(gam), math.sin(gam)]); keep = np.array([dd[1], -dd[0]])
            else:
                p0 = np.array([max(bx) - 1.5, 0.0]); dd = np.array([-math.cos(gam), math.sin(gam)]); keep = np.array([-dd[1], dd[0]])
            cell = cell.intersection(Polygon([tuple(p0 - dd * 1e4), tuple(p0 + dd * 1e4), tuple(p0 + dd * 1e4 + keep * 1e4), tuple(p0 - dd * 1e4 + keep * 1e4)]))
        dmax = Dmax if Dmax else 1e4
        cell = cell.intersection(sbox(-1e4, 0, 1e4, dmax))
        if cell.is_empty or cell.area < Amin: continue   # (banca r7) aba de po pequena nao sustenta nada: suprimida
        cp = list(cell.exterior.coords)[:-1]
        if not Polygon(cp).exterior.is_ccw: cp = cp[::-1]
        rad = {q: 2.0 for q, c in enumerate(cp) if c[1] > 0.5}
        cp = fillet(cp, rad)
        base = [c for c in cp if abs(c[1]) < 1e-6]
        ua, ub = min(c[0] for c in base), max(c[0] for c in base)
        pts = [(R(X[i] + uu), R(yD + dr * vv)) for uu, vv in cp]
        pc.add('AP' + end + str(i), 'Aba de po', 'Dust flap', 'dust', pts, ids[i], [(R(X[i] + ua), yD), (R(X[i] + ub), yD)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})




def visor_prisma(pc, info, tipo, wall=None):
    """(rodada 8, revisado pela banca) Janela (visor) na parede onde entra a lingueta do topo (Frente) ou em outra parede 'wall'.
    - margem lateral m = max(8; 0,18 x largura); ponta onde uma lingueta entra por dentro: Tk + 6 mm (lingueta + borda do acetato nao raspam);
      ponta sem lingueta: m. Minimo 15 x 25 mm (senao recusa).
    - redondo centrado na parede (em A/2) quando cabe; senao no espaco livre.
    - logo: area_logo = maior faixa segura (cima/baixo) da parede; se < 20 mm de altura, a logo principal vai para a tampa.
    Devolve o texto do passo de montagem do acetato (com as sobras em mm)."""
    from molderto import rrect, circle
    i = info['tuck'] if wall is None else wall
    xa = info['X'][i]; w = info['s'][i]; H = info['H']; Tk = info['Tk']; t = H - info.get('A', H)
    bt = info['hinge'] if info['fecho'] == 'reversa' else info['tuck']      # parede onde entra a lingueta de baixo
    m = max(8.0, 0.18 * w)
    lt, lb = (i == info['tuck']), (i == bt)
    y1 = H - (Tk + 6.0 if lt else m)
    y0 = (Tk + 6.0) if lb else m
    ww = w - 2 * m; hh = y1 - y0
    assert ww >= 15 and hh >= 25, 'visor: parede pequena demais (janela %.0f x %.0f mm; minimo 15 x 25). Aumente C ou A.' % (ww, hh)
    if tipo == 'redondo':
        r = min(ww, hh) / 2
        cy = H / 2 if (y0 + r <= H / 2 <= y1 - r) else (y0 + y1) / 2
        pts = circle(xa + w / 2, cy, r, 72)
        jy0, jy1 = cy - r, cy + r
    else:
        pts = rrect(xa + m, y0, xa + w - m, y1, 4.0)
        jy0, jy1 = y0, y1
    pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
    pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
    # faixas seguras para a logo (3 mm dos vincos/bordas e 3 mm da janela)
    pid = info['ids'][i]
    fb = (xa + 3, 3.0 + 0.4, xa + w - 3, jy0 - 3); ft = (xa + 3, jy1 + 3, xa + w - 3, H - 3.0 - 0.4)
    best = max((fb, ft), key=lambda r_: r_[3] - r_[1])
    for a in pc.art:
        if a['panel'] == pid and a.get('principal'):
            if best[3] - best[1] >= 20:
                a['area_logo'] = [(R(best[0]), R(best[1])), (R(best[2]), R(best[1])), (R(best[2]), R(best[3])), (R(best[0]), R(best[3]))]
                a['nota'] = 'logo na faixa area_logo (fora da janela); alternativa: tampa'
            else:
                a['principal'] = False
                a['nota'] = 'faixa fora da janela menor que 20 mm: so texto pequeno/cor; logo principal na tampa'
                for b in pc.art:
                    if b['panel'] == 'TC': b['principal'] = True; b['nota'] = 'face principal da logo (a frente tem visor)'
    sl = int(math.floor(min(8.0, m - 3))); sp = 3
    return ('Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela: cortar o acetato %g mm maior que a janela de cada lado '
            'na largura e %g mm maior em cima e embaixo (nao pode chegar na lingueta nem nos vincos).' % (sl, sp))
