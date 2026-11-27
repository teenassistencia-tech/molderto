# -*- coding: utf-8 -*-
"""MOLDERTO (27/11, rodada 1) - bandeja de PAREDES INCLINADAS (tronco de piramide) com abas de cola nos cantos.
Base para: E0039 bandeja inclinada (barca/delivery), E0040 caixa hamburguer (concha).
Convencao igual a molderto_pecas.bandeja(): base na origem, vista por baixo (lado impresso), paredes dobram para longe (z < 0).
As abas de cola sao desenhadas pelo POUSO: a regiao da parede vizinha onde a aba vai deitar (recuada c0 da base e da borda)
e levada para a faca em coordenadas (ao longo da aresta, distancia da aresta). Depois a aba e afastada 1,5 mm de qualquer outra peca na faca."""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from molderto import R, fillet
from molderto_pecas import cola_recuada


def _hp(a, b, inside_pt, off):
    """semi-plano do lado de inside_pt da reta ab, recuado 'off' (poligono grande)."""
    a = np.array(a, float); b = np.array(b, float); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]])
    if (np.array(inside_pt) - a) @ n < 0: n = -n
    a2 = a + n * off; BIG = 1e4
    return Polygon([tuple(a2 - u * BIG), tuple(a2 + u * BIG), tuple(a2 + u * BIG + n * BIG), tuple(a2 - u * BIG + n * BIG)])


def insere_no_lado(pts, novos):
    """insere pontos que caem sobre os lados do poligono (na ordem do lado)."""
    out = list(pts)
    for q in novos:
        if q in out: continue
        best = None
        for i in range(len(out)):
            a = np.array(out[i]); b = np.array(out[(i + 1) % len(out)]); p = np.array(q)
            L = np.linalg.norm(b - a)
            if L < 1e-9: continue
            u = (b - a) / L; s = (p - a) @ u; d = abs((p - a)[0] * u[1] - (p - a)[1] * u[0])
            if -1e-6 < s < L + 1e-6 and d < 1e-3 and (best is None or d < best[1]): best = (i, d)
        if best: out.insert(best[0] + 1, q)
    return out


def aba_pouso(W_edge, W_poly, S_edge, S_poly, g, c0):
    """W_edge=(p0,p1) aresta da parede que leva a aba (base->borda); S_edge=(q0,q1) mesma aresta vista na parede de pouso.
    Devolve o poligono da aba na faca (lado de fora de W)."""
    q0, q1 = np.array(S_edge[0], float), np.array(S_edge[1], float)
    eq = (q1 - q0) / np.linalg.norm(q1 - q0); nq = np.array([-eq[1], eq[0]])
    Sp = Polygon(S_poly)
    if Sp.contains(Point(*(q0 + eq * 1.0 + nq * 0.5))) is False: nq = -nq
    # lados de S vizinhos da aresta compartilhada (base e borda) recuados c0
    pts = [np.array(p, float) for p in S_poly]; N = len(pts)
    region = Sp
    for i in range(N):
        a, b = pts[i], pts[(i + 1) % N]
        on = lambda p: abs((p - q0) @ nq) < 1e-6
        if on(a) and on(b): continue
        if np.linalg.norm(a - q0) < 1e-6 or np.linalg.norm(b - q0) < 1e-6 or np.linalg.norm(a - q1) < 1e-6 or np.linalg.norm(b - q1) < 1e-6:
            region = region.intersection(_hp(a, b, Sp.representative_point().coords[0], c0))
    region = region.intersection(_hp(tuple(q0 + nq * g), tuple(q1 + nq * g), tuple(q0), 0.0))
    p0, p1 = np.array(W_edge[0], float), np.array(W_edge[1], float)
    ep = (p1 - p0) / np.linalg.norm(p1 - p0); npo = np.array([-ep[1], ep[0]])
    if Polygon(W_poly).contains(Point(*(p0 + ep * 1.0 + npo * 0.5))): npo = -npo
    out = []
    for x, y in region.exterior.coords[:-1]:
        v = np.array([x, y]) - q0; s = v @ eq; d = v @ nq
        P = p0 + ep * s + npo * d
        out.append((R(P[0]), R(P[1])))
    return out


def bandeja_inclinada(pc, Bx, By, A, delta, t, pre='', nomes=None, base_nome=('Fundo', 'Base'), up_paredes=(0, 0, -1), base_art=True, borda_livre=('PF', 'PV', 'PE', 'PD'), principal=None):
    """Bandeja de 4 cantos colados com paredes inclinadas 'delta' graus para fora. Bx, By = base vinco a vinco; A = altura vertical das paredes.
    Paredes frente/verso recuam t em cada ponta e levam as abas de cola (gruda por dentro das laterais)."""
    d = math.radians(delta); c, s = math.cos(d), math.sin(d)
    a = R(A * math.tan(d)); hs = R(A / c)
    nm = {'PF': ('Parede frente', 'Front wall'), 'PV': ('Parede verso', 'Back wall'), 'PE': ('Parede esquerda', 'Left wall'), 'PD': ('Parede direita', 'Right wall')}
    if nomes: nm.update(nomes)
    B = pre + 'B'
    pc.add(B, base_nome[0], base_nome[1], 'face', [(0, 0), (Bx, 0), (Bx, By), (0, By)])
    ang = R(90 - delta)
    W = {'PF': [(t, 0), (R(Bx - t), 0), (R(Bx - t + a), -hs), (R(t - a), -hs)],
         'PV': [(t, By), (R(t - a), R(By + hs)), (R(Bx - t + a), R(By + hs)), (R(Bx - t), By)],
         'PE': [(0, 0), (0, By), (-hs, R(By + a)), (-hs, -a)],
         'PD': [(Bx, 0), (R(Bx + hs), -a), (R(Bx + hs), R(By + a)), (Bx, By)]}
    hinge = {'PF': [(t, 0), (R(Bx - t), 0)], 'PV': [(t, By), (R(Bx - t), By)], 'PE': [(0, 0), (0, By)], 'PD': [(Bx, 0), (Bx, By)]}
    rim = {'PF': (2, 3), 'PV': (1, 2), 'PE': (2, 3), 'PD': (1, 2)}
    for k in ('PF', 'PV', 'PE', 'PD'):
        pts = fillet(W[k], {i: 3.0 for i in rim[k]}) if k in borda_livre else W[k]   # (licao r6) canto agudo da borda com R3
        pc.add(pre + k, nm[k][0], nm[k][1], 'face', pts, B, hinge[k], ang, cover=(W[k] if k in borda_livre else None))
    # abas de cola: frente/verso -> laterais
    g = R(max(8, min(15, By / 2 - 2, hs - 4)))
    c0 = 1.5 if t < 1 else R(t + 1.0)
    tab_ang = R(math.degrees(math.acos(s * s)))
    tabs = []
    for wk, ek, tgt, wp0, wp1, sp0, sp1 in (
            ('PF', 'E', 'PE', (t, 0), (R(t - a), -hs), (0, 0), (-hs, -a)),
            ('PF', 'D', 'PD', (R(Bx - t), 0), (R(Bx - t + a), -hs), (Bx, 0), (R(Bx + hs), -a)),
            ('PV', 'E', 'PE', (t, By), (R(t - a), R(By + hs)), (0, By), (-hs, R(By + a))),
            ('PV', 'D', 'PD', (R(Bx - t), By), (R(Bx - t + a), R(By + hs)), (Bx, By), (R(Bx + hs), R(By + a)))):
        tp = aba_pouso((wp0, wp1), W[wk], (sp0, sp1), W[tgt], g, 5.0)   # pouso 5 mm abaixo da borda (fica abaixo do raio R3, tangente ate ~4 mm)
        tabs.append((pre + 'C' + wk[1] + ek, pre + wk, pre + tgt, (wp0, wp1), tp))
    info = {'a': a, 'hs': hs, 'g': g, 'c0': c0, 'tab_ang': tab_ang, 'tabs': tabs, 'W': W, 'ang': ang}
    pc.art.append({'panel': B, 'up3d': (0, 1, 0), 'principal': False}) if base_art else None
    for k in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': pre + k, 'up3d': up_paredes, 'principal': k == principal})
    return info


def finaliza_abas(pc, infos, folga=3.0):
    """Cria as abas de cola depois que todas as pecas existem: tira 3 mm (banca 27/11, corte: canal 0 ou >= 3 mm) de qualquer outro painel (exceto a parede-mae),
    acha o eixo (trecho da aresta dentro da aba) e insere os vertices do eixo na parede."""
    for info in infos:
        for pid, wall, tgt, (p0, p1), tp in info['tabs']:
            others = unary_union([q.poly.buffer(folga) for k, q in pc.panels.items() if k != wall] or [Polygon()])
            g = Polygon(tp).buffer(0).difference(others)
            g = g.buffer(-1.5, join_style=2).buffer(1.5, join_style=2)   # tira lasca fina (< 3 mm) que sobra no pe da aba
            if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
            edge = LineString([p0, p1])
            ax = edge.intersection(g.buffer(1e-4))
            if ax.geom_type != 'LineString': ax = max(ax.geoms, key=lambda q: q.length)
            a0 = (R(ax.coords[0][0]), R(ax.coords[0][1])); a1 = (R(ax.coords[-1][0]), R(ax.coords[-1][1]))
            ring = [(R(x), R(y)) for x, y in g.simplify(0.01).exterior.coords[:-1]]
            onl = [i for i, p in enumerate(ring) if edge.distance(Point(p)) < 1e-3]
            # gira o anel para comecar no ponto da aresta e manter so os 2 extremos sobre a aresta
            off = [p for p in ring if edge.distance(Point(p)) >= 1e-3]
            k = next(i for i in range(len(ring)) if i in onl and (i + 1) % len(ring) not in onl)   # ultimo ponto sobre a aresta antes de sair
            seq = ring[k + 1:] + ring[:k + 1]
            seq = [p for p in seq if edge.distance(Point(p)) >= 1e-3]
            first_on = ring[k]
            end_pt = a1 if math.dist(first_on, a1) < math.dist(first_on, a0) else a0
            start_pt = a0 if end_pt == a1 else a1
            pts = [start_pt, end_pt] + seq
            rad = {i: 1.5 for i in range(2, len(pts))}
            pts = fillet(pts, rad)
            a0, a1 = start_pt, end_pt
            pc.add(pid, 'Aba de cola', 'Glue tab', 'glue', pts, wall, [a0, a1], info['tab_ang'])
            pc.panels[wall].pts = insere_no_lado(pc.panels[wall].pts, [a0, a1])
            gg = Polygon(pts).difference(LineString([a0, a1]).buffer(2.0, cap_style=2))
            if gg.geom_type != 'Polygon': gg = max(gg.geoms, key=lambda q: q.area)
            gc = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
            pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                            'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
            pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})


def planos_bandeja(Bx, By, A, delta, z0=0.0, pre=''):
    """planos (normal para fora, d) e faces 3D da bandeja montada no referencial da faca (base em z = z0, paredes para z < z0)."""
    d = math.radians(delta); c, s = math.cos(d), math.sin(d); a = A * math.tan(d)
    pl = {pre + 'B': ((0, 0, 1.0), z0),
          pre + 'PF': ((0, -c, s), s * z0), pre + 'PV': ((0, c, s), c * By + s * z0),
          pre + 'PE': ((-c, 0, s), s * z0), pre + 'PD': ((c, 0, s), c * Bx + s * z0)}
    zt = z0 - A
    fc = {pre + 'B': [(0, 0, z0), (Bx, 0, z0), (Bx, By, z0), (0, By, z0)],
          pre + 'PF': [(0, 0, z0), (Bx, 0, z0), (Bx + a, -a, zt), (-a, -a, zt)],
          pre + 'PV': [(0, By, z0), (Bx, By, z0), (Bx + a, By + a, zt), (-a, By + a, zt)],
          pre + 'PE': [(0, 0, z0), (0, By, z0), (-a, By + a, zt), (-a, -a, zt)],
          pre + 'PD': [(Bx, 0, z0), (Bx, By, z0), (Bx + a, By + a, zt), (Bx + a, -a, zt)]}
    return ({k: (tuple(R(x) for x in n), R(dd)) for k, (n, dd) in pl.items()}, {k: [tuple(R(x) for x in p) for p in v] for k, v in fc.items()})
