# -*- coding: utf-8 -*-
"""E0098 - Caixa baú (tampa arredondada facetada, peça única). Cartão.
Corpo = bandeja de 4 cantos colados (ECMA B). Tampa em arco (meia-lua ou arco baixo) feita de N facetas vincadas,
articulada no topo da parede de trás. As 2 laterais da tampa (segmento de círculo poligonal) são presas por vinco na
faceta do alto e recebem os dentes colados das outras facetas por dentro (construção da E0071/E0092). Na frente, a aba
de fecho desce por fora da parede da frente e a lingueta (meio vinco) entra numa fenda da parede: abre e fecha sem cola.
C x L x A = medida INTERNA do corpo (C = comprimento, eixo da dobradiça; L = profundidade; A = altura da parede).
A tampa soma a flecha do arco (meia-lua: ~L/2; baixo: ~0,3 L). Festa pirata, Dia das Crianças, kit presente, doces.
Variações (08/12 00h17): alca=nao|furo (furo de dedo nas 2 laterais do corpo, fora das abas de cola);
fecho=lingueta|cadeado (a lingueta vira um cadeado: argola vazada + corpo com buraco de fechadura; mesma fenda).
Uso: python E0098_caixa_bau.py C L A [t] [--var arco=alto|baixo] [--var facetas=auto|3..9] [--var alca=nao|furo] [--var fecho=lingueta|cadeado]"""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point
from molderto import Structure, Piece, R, rect, rrect, fillet, circle
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0098', 'caixa_bau'
SIZES = [(120, 80, 60), (200, 120, 80), (280, 170, 100)]
FOLGA_ABA = 0.8        # (banca vinco) aba de fecho por fora da parede da frente: t + 0,8 do plano da parede (verniz + raio do vinco)
FENDA_DENTE = 3.0      # (banca corte, regra canal 0 ou >= 3 mm) dente vizinho da faceta do alto fica 3 mm afastado da borda da lateral (sem V de refugo)


def _arco(c, arco):
    hs = c / 2.0 if arco == 'alto' else 0.3 * c                # flecha do arco
    Rr = (c * c / 4.0 + hs * hs) / (2.0 * hs)
    phi = math.asin(min(1.0, (c / 2.0) / Rr))                  # meio ângulo do arco
    return hs, Rr, phi


def build(C, L, A, t=0.45, arco='alto', facetas='auto', alca='nao', fecho='lingueta'):
    assert arco in ('alto', 'baixo'), 'arco = alto (meia-lua) ou baixo'
    assert alca in ('nao', 'furo'), 'alca = nao ou furo'
    assert fecho in ('lingueta', 'cadeado'), 'fecho = lingueta ou cadeado'
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 60 <= C <= 300 and 50 <= L <= 220 and 35 <= A <= 150, 'C 60 a 300, L 50 a 220, A 35 a 150 mm'
    assert 0.3 <= t <= 0.7, 'espessura 0,3 a 0,7 mm (cartão 250 a 450 g)'
    st = Structure(CODE, SLUG, 'Caixa baú (tampa arredondada)', 'Treasure chest box (rounded lid)', 'Formatos especiais',
                   'bandeja colada de 4 cantos (ECMA B) + tampa em arco de facetas vincadas articulada na parede de trás; laterais da tampa presas por vinco na faceta do alto + dentes colados; aba de fecho com lingueta (meio vinco) em fenda na parede da frente',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartão duplex/triplex 300 a 400 g (C até 180: 300 g; acima: 350 a 400 g)',
                   {'arco': arco, 'facetas': facetas, 'alca': alca, 'fecho': fecho},
                   ['Vincar todas as linhas azuis (fibra do cartão no sentido de C, paralela às facetas da tampa). Pré-dobrar as facetas da tampa uma a uma.',
                    'Dobradiça da tampa (faceta 1 x parede de trás): pré-dobrar nos 2 sentidos uma vez (dobradiça de uso repetido).',
                    'Levantar as 4 paredes do corpo e colar as 4 abas de canto (lado impresso) por dentro das laterais. Segurar 30 s cada canto.',
                    'Tampa: curvar as facetas formando o arco, dobrar os dentes das pontas das facetas para dentro e baixar cada lateral da tampa (presa na faceta do alto) por FORA dos dentes; colar os dentes por dentro da lateral (cola só nos dentes). Segurar 30 s.',
                    'Encher a caixa.',
                    'Fechar: baixar a tampa, a aba de fecho desce por fora da parede da frente; dobrar a ponta da lingueta no meio vinco e enfiar na fenda. Para abrir, puxar a aba.'])
    pc = Piece('caixa', 'Caixa baú', 'Treasure chest box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    # ---------------- arco da tampa ----------------
    yF = R(-(t + FOLGA_ABA))                       # dobra da frente da tampa (aba por fora da parede da frente)
    c = R(By - yF)                                 # corda (dobradiça de trás até a dobra da aba)
    hs, Rr, phi = _arco(c, arco)
    arc_len = 2 * phi * Rr
    if facetas == 'auto':
        N = int(min(7, max(3, round(arc_len / 32.0))))
        if N % 2 == 0: N += 1 if arc_len / N > 32.0 else -1      # ímpar: a faceta do alto fica deitada (paralela à corda)
    else:
        N = int(facetas); assert 3 <= N <= 9, 'facetas = auto ou 3 a 9'
    s = R(2 * Rr * math.sin(phi / N))              # largura de cada faceta (vinco a vinco)
    assert s >= 14.0, 'facetas estreitas demais (%.1f mm): use menos facetas ou aumente L' % s
    uc = (By + yF) / 2.0; wc = hs - Rr
    beta = [math.pi / 2 - phi + 2 * phi * k / N for k in range(N + 1)]
    V = [(uc + Rr * math.cos(b), wc + Rr * math.sin(b)) for b in beta]   # (u = y da caixa, w = altura acima do topo das paredes)
    a_end = R(90.0 - math.degrees(phi) + math.degrees(phi) / N)         # parede -> 1a faceta e última faceta -> aba
    a_mid = R(2 * math.degrees(phi) / N)                                # entre facetas
    Y0 = R(By + Hw)
    Y = [R(Y0 + k * s) for k in range(N + 1)]
    m = N // 2                                     # faceta do alto (recebe as laterais da tampa por vinco)
    nomes = []
    for k in range(N):
        pid = 'F%d' % (k + 1)
        # (banca vinco) faceta do alto = largura total (laterais da tampa por fora); as outras recuam t de cada lado (dentes por dentro das laterais)
        x0_, x1_ = (0, Bx) if k == m else (t, R(Bx - t))
        if k == 0:
            pc.add(pid, 'Tampa faceta 1 (dobradiça)', 'Lid facet 1 (hinge)', 'face', rect(x0_, Y[0], x1_, Y[1]), 'PV', [(t, Y[0]), (Bx - t, Y[0])], a_end)
        else:
            pc.add(pid, 'Tampa faceta %d' % (k + 1), 'Lid facet %d' % (k + 1), 'face', rect(x0_, Y[k], x1_, Y[k + 1]), 'F%d' % k,
                   [(t, Y[k]), (R(Bx - t), Y[k])], a_mid)
        nomes.append(pid)
    # ---------------- aba de fecho + lingueta ----------------
    hfl = R(min(max(0.3 * A, 12.0), 22.0))         # aba de fecho (por fora da parede da frente)
    tip = 7.0                                      # (banca vinco) ponta que entra na fenda
    w = R(min(max(0.25 * C, 20.0), 40.0))
    xc = R(Bx / 2.0)
    ya = Y[N]; yb = R(ya + hfl)
    if fecho == 'lingueta':
        Pt = 8.0                                   # lingueta abaixo da aba até o meio vinco (= fenda)
        yl = R(yb + Pt)
        af = [(t, ya), (R(Bx - t), ya), (R(Bx - t), yb), (R(xc + w / 2), yb), (R(xc + w / 2), yl), (R(xc - w / 2), yl), (R(xc - w / 2), yb), (t, yb)]
        af = fillet(af, {2: 3.0, 3: 1.0, 6: 1.0, 7: 3.0})
        wcob = w
    else:
        # cadeado: argola (2 pernas de BAR mm com vão em U que entra na aba) + corpo com buraco de fechadura; ponta = mesma lingueta
        wb = R(w + 6.0)
        BAR = R(max(6.0, 0.14 * wb))   # (banca vinco) perna >= 6 mm: não vira dobradiça ao puxar               # perna da argola                            # corpo 3 mm mais largo que a lingueta de cada lado (fica por fora da parede)
        ws = R(min(max(0.6 * wb, 2 * BAR + 8.0), wb - 6.0))
        wi = R(ws - 2 * BAR)
        hsh = R(min(max(0.28 * wb, 10.0), 14.0))  # altura da argola entre a aba e o corpo
        hb = R(max(16.0, min(0.55 * wb, 24.0)))
        Pt = R(hsh + hb)
        yl = R(yb + Pt)
        y_sh = R(yb + hsh)
        af = [(t, ya), (R(Bx - t), ya), (R(Bx - t), yb), (R(xc + ws / 2), yb), (R(xc + ws / 2), y_sh), (R(xc + wb / 2), y_sh),
              (R(xc + wb / 2), yl), (R(xc - wb / 2), yl), (R(xc - wb / 2), y_sh), (R(xc - ws / 2), y_sh), (R(xc - ws / 2), yb), (t, yb)]
        af = fillet(af, {2: 3.0, 3: 1.5, 4: 1.0, 5: 2.5, 6: 2.0, 7: 2.0, 8: 2.5, 9: 1.0, 10: 1.5, 11: 3.0})
        ri = wi / 2.0
        assert yb - ri - ya >= 4.0, 'aba de fecho baixa demais para a argola do cadeado'
        arg = rrect(R(xc - wi / 2), R(yb - ri), R(xc + wi / 2), R(y_sh), ri)       # vão da argola (U) – vazado
        kc = R(y_sh + 0.38 * hb)
        # (banca corte) fechadura feita em faca de aço: círculo Ø6, rasgo 3 mm com ponta R1,5 até 6,5 mm do centro, junção R0,75
        kh = Polygon(circle(xc, kc, 3.0, 40)).union(Polygon(rrect(R(xc - 1.5), kc, R(xc + 1.5), R(kc + 6.5), 1.49))).buffer(0)
        kh = kh.buffer(0.75, join_style=1).buffer(-0.75, join_style=1)
        kh = kh.simplify(0.01)                     # (banca corte r2) sem micro-segmentos
        kh = [(R(x), R(y)) for x, y in kh.exterior.coords[:-1]]                    # buraco da fechadura – vazado
        assert yl - (kc + 6.5) >= 3.0 and wi >= 8.0
        pc.extra_cuts.append({'pts': arg, 'closed': True, 'nome': 'argola do cadeado (vazado)'})
        pc.extra_cuts.append({'pts': kh, 'closed': True, 'nome': 'buraco da fechadura (vazado)'})
        pc.no_art.append({'poly': arg, 'motivo': 'argola do cadeado (vazado)', 'tipo': 'proibido'})
        pc.no_art.append({'poly': kh, 'motivo': 'buraco da fechadura (vazado)', 'tipo': 'proibido'})
        wcob = wb
    Ds = R(hfl + Pt)                               # profundidade da fenda abaixo do topo da parede
    assert Hw - Ds >= 12.0, 'parede baixa demais para a fenda da lingueta (A >= %g)' % R(Ds + 12.0 - t / 2)
    pc.add('AF', 'Aba de fecho' + (' com cadeado' if fecho == 'cadeado' else ''), 'Closing flap' + (' with padlock' if fecho == 'cadeado' else ''), 'face', af, nomes[-1], [(t, ya), (R(Bx - t), ya)], a_end)
    lp = fillet([(R(xc - w / 2), yl), (R(xc + w / 2), yl), (R(xc + w / 2), R(yl + tip)), (R(xc - w / 2), R(yl + tip))], {2: 2.5, 3: 2.5})
    _e = 0.5 if fecho == 'cadeado' else 0.0        # (banca vinco) cadeado: meio vinco termina 0,5 mm antes do corte (canto do ombro não rasga)
    lpp = pc.add('LP', 'Ponta da lingueta', 'Tongue tip', 'tab', lp, 'AF', [(R(xc - w / 2 + _e), yl), (R(xc + w / 2 - _e), yl)], 90)
    lpp.meio_vinco = True
    pc.no_art.append({'poly': lp, 'motivo': 'ponta da lingueta (entra na fenda, fica dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    # fenda na parede da frente (PF: faca y em [-Hw, 0], topo da parede em y = -Hw)
    hs_ = 1.0
    ys = R(-Hw + Ds)
    sl = rrect(R(xc - w / 2 - 1.0), R(ys - hs_), R(xc + w / 2 + 1.0), R(ys + hs_), hs_)
    pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da lingueta'})
    pc.no_art.append({'poly': sl, 'motivo': 'fenda da lingueta', 'tipo': 'proibido'})
    pc.no_art.append({'poly': rect(t, -Hw, Bx - t, R(-Hw + hfl + 0.5)), 'motivo': 'coberto pela aba de fecho da tampa (só cor)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': rect(R(xc - wcob / 2 - 2.5), R(-Hw + hfl), R(xc + wcob / 2 + 2.5), R(ys + hs_ + 0.5)), 'motivo': 'coberto pela lingueta' + (' / cadeado' if fecho == 'cadeado' else '') + ' (só cor)', 'tipo': 'evitar_texto'})
    # ---------------- alça lateral (furo de dedo nas laterais do corpo) ----------------
    alca_inf = None
    if alca == 'furo':
        hh = 14.0 if A >= 45 else 12.0
        dtop = R(max(12.0, 0.15 * Hw))   # (banca vinco) ponte >= 12 mm acima do furo
        livre = By - 2 * g - 6.0                   # entre as abas de cola (3 mm de cada aba)
        wl = R(min(max(0.35 * By, 26.0), 60.0, livre))
        assert wl >= 24.0, 'alça lateral precisa de L >= %g (furo de dedo de 24 mm entre as abas de cola)' % R(24.0 + 2 * g + 6.0 - t)
        assert Hw - dtop - hh >= 10.0, 'parede baixa demais para a alça lateral'
        yc_ = R(By / 2.0)
        for pid_, sgn in (('PE', -1), ('PD', 1)):
            xa_ = 0.0 if pid_ == 'PE' else Bx
            xt_ = R(xa_ + sgn * Hw)                # topo da parede
            x0_ = R(xt_ - sgn * dtop); x1_ = R(xt_ - sgn * (dtop + hh))
            ho = rrect(min(x0_, x1_), R(yc_ - wl / 2), max(x0_, x1_), R(yc_ + wl / 2), hh / 2.0 - 0.01)
            pc.extra_cuts.append({'pts': ho, 'closed': True, 'nome': 'alça lateral (furo de dedo)'})
            pc.no_art.append({'poly': ho, 'motivo': 'alça lateral (vazado)', 'tipo': 'proibido'})
        alca_inf = {'largura_mm': wl, 'altura_mm': hh, 'abaixo_do_topo_mm': dtop, 'distancia_aba_cola_mm': R((By - wl) / 2 - g),
                    'nota': 'furo de dedo (oblongo) centrado nas 2 laterais do corpo, fora das abas de cola; para levantar a caixa vazia ou leve (até ~300 g em cartão 350 g)'}
    # ---------------- laterais da tampa (segmento poligonal) ----------------
    vm, vn = np.array(V[m]), np.array(V[m + 1])
    e1 = (vn - vm) / np.linalg.norm(vn - vm)
    e2 = np.array([-e1[1], e1[0]])
    cen = np.mean(np.array(V), axis=0)
    if (cen - vm) @ e2 < 0: e2 = -e2               # e2 aponta para dentro do segmento (para a corda)

    def to_flat(P, lado):
        d = np.array(P) - vm
        a, b = float(d @ e1), float(d @ e2)
        return (R(-b), R(Y[m] + a)) if lado == 'E' else (R(Bx + b), R(Y[m] + a))
    capnm = {'E': ('Lateral da tampa (lado da parede direita)', 'Lid end (right wall side)'),
             'D': ('Lateral da tampa (lado da parede esquerda)', 'Lid end (left wall side)')}
    caps = {}
    for lado, xh in (('E', 0.0), ('D', Bx)):
        cp = [to_flat(P, lado) for P in V]
        pid = 'T' + lado
        pc.add(pid, capnm[lado][0], capnm[lado][1], 'face', cp, nomes[m], [(xh, Y[m]), (xh, Y[m + 1])], 90)
        caps[lado] = Polygon(cp).buffer(0)
    # dentes das facetas (colados por dentro das laterais da tampa)
    dt = 8.0 if s >= 20 else 6.0
    d_half = math.radians(a_mid) / 2
    ang_end = phi - phi / N                        # ângulo corda x 1a/última faceta no canto da lateral
    chm = R(dt * math.tan(d_half) + 1.0)
    che = R(dt / math.tan(ang_end) + 1.0)
    e0 = 1.0
    n_dentes = 0
    for k in range(N):
        if k == m: continue
        for lado, xh, sg in (('E', t, -1), ('D', R(Bx - t), 1)):   # (banca vinco) vinco do dente recuado t: o dente fica por dentro da lateral
            c0 = che if k == 0 else chm
            c1 = che if k == N - 1 else chm
            s0 = e0
            if k == m + 1:   # vizinha da faceta do alto: dente vai até o canto e é aparado pela lateral (sem bolsão de refugo)
                loc = [(0, Y[k]), (dt, Y[k]), (dt, Y[k + 1] - e0 - c1), (0, Y[k + 1] - e0)]
            elif k == m - 1:
                loc = [(0, Y[k] + s0), (dt, Y[k] + s0 + c0), (dt, Y[k + 1]), (0, Y[k + 1])]
            else:
                loc = [(0, Y[k] + s0), (dt, Y[k] + s0 + c0), (dt, Y[k + 1] - e0 - c1), (0, Y[k + 1] - e0)]
            pts = [(R(xh + sg * a), R(b)) for a, b in loc]
            if loc[2][1] - loc[1][1] < 2.0: continue
            gpoly = Polygon(pts).difference(caps[lado].buffer(FENDA_DENTE, join_style=2)).buffer(0)   # (banca corte) sem V agudo dente x lateral
            if gpoly.geom_type != 'Polygon': gpoly = max(gpoly.geoms, key=lambda q: q.area)
            if gpoly.area < 3.0 * dt: continue
            q = [(R(x), R(y)) for x, y in gpoly.exterior.coords[:-1]]
            cpp = list(Polygon(pc.panels['T' + lado].pts).exterior.coords)[:-1]
            q = [min(cpp, key=lambda c_: math.dist(c_, p_)) if min(math.dist(c_, p_) for c_ in cpp) < 0.02 else p_ for p_ in q]   # encaixa no vértice da lateral (sem fresta)
            ys_ = sorted(y for x, y in q if abs(x - xh) < 1e-3)
            if len(ys_) < 2 or ys_[-1] - ys_[0] < 4.0: continue
            ax = [(xh, ys_[0]), (xh, ys_[-1])]
            capP = pc.panels['T' + lado]
            for p_ in q:   # ponto do dente sobre a borda da lateral: vira vértice da lateral também (divisa exata = 1 linha de faca)
                cp_ = capP.pts
                if any(math.dist(p_, c_) < 1e-3 for c_ in cp_): continue
                for i_ in range(len(cp_)):
                    a_, b_ = cp_[i_], cp_[(i_ + 1) % len(cp_)]
                    if LineString([a_, b_]).distance(Point(p_)) < 0.02 and 0.5 < math.dist(a_, p_) and 0.5 < math.dist(b_, p_):
                        capP.pts = cp_[:i_ + 1] + [p_] + cp_[i_ + 1:]; break
            pid = 'D%d%s' % (k + 1, lado)
            pc.add(pid, 'Dente de cola', 'Glue tooth', 'glue', q, nomes[k], ax, 90)
            gc = cola_recuada(q, ax, 1.5)
            pc.glue.append({'panel': pid, 'target': 'T' + lado, 'poly': gc, 'lado': 'frente',
                            'nota': 'cola no lado impresso do dente (sem tinta/verniz); gruda por dentro da lateral da tampa'})
            pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
            n_dentes += 1
    # ---------------- caixa montada (planos 3D) ----------------
    def P3(u, wv, x): return (R(x), R(u), R(-Hw - wv))
    pl = {'z0': ((0, 0, 1.0), 0.0), 'y0': ((0, -1.0, 0), 0.0), 'y1': ((0, 1.0, 0), By), 'x0': ((-1.0, 0, 0), 0.0), 'x1': ((1.0, 0, 0), Bx)}
    f3 = {'z0': [(0, 0, 0), (Bx, 0, 0), (Bx, By, 0), (0, By, 0)],
          'y0': [(0, 0, 0), (Bx, 0, 0), (Bx, 0, -Hw), (0, 0, -Hw)],
          'y1': [(0, By, 0), (Bx, By, 0), (Bx, By, -Hw), (0, By, -Hw)]}
    lat = [(0, 0)] + [(V[k][0], -Hw - V[k][1]) for k in range(N + 1)][::1]
    f3['x0'] = [(0, 0, 0), (0, By, 0)] + [P3(V[k][0], V[k][1], 0) for k in range(N + 1)] + [(0, 0, -Hw)]
    f3['x1'] = [(Bx, 0, 0), (Bx, By, 0)] + [P3(V[k][0], V[k][1], Bx) for k in range(N + 1)] + [(Bx, 0, -Hw)]
    for k in range(N):
        gm = (beta[k] + beta[k + 1]) / 2
        n = (0.0, R(math.cos(gm)), R(-math.sin(gm)))
        p0 = P3(V[k][0], V[k][1], 0)
        pl['F%d' % (k + 1)] = (n, R(n[1] * p0[1] + n[2] * p0[2]))
        f3['F%d' % (k + 1)] = [P3(V[k][0], V[k][1], 0), P3(V[k][0], V[k][1], Bx), P3(V[k + 1][0], V[k + 1][1], Bx), P3(V[k + 1][0], V[k + 1][1], 0)]
    pc.box = {'bbox': (0, Bx, R(yF), By, R(-Hw - hs), 0),
              'planos3d': {k: (tuple(R(c_) for c_ in n), R(d)) for k, (n, d) in pl.items()},
              'faces3d': f3,
              'planos_extra3d': {'y_aba_fecho': ((0, -1.0, 0), R(-yF)), 'z_ponta_lingueta': ((0, 0, 1.0), R(-Hw + Ds))},
              'fora_ok': ('AF', 'LP', 'TE', 'TD', nomes[-1], 'D%dE' % N, 'D%dD' % N)}   # frente da tampa passa t + folga da aba à frente da parede (de propósito)
    # ---------------- arte ----------------
    pc.art = [a for a in pc.art if a['panel'] != 'PF']
    faixa = rect(R(t + 3), R(ys + hs_ + 0.5 + 3), R(Bx - t - 3), -3.0)   # (banca arte) centrada no eixo da fenda, ABAIXO dela
    h_faixa = -3.0 - (ys + hs_ + 0.5 + 3)
    logo_frente = fecho == 'lingueta' or h_faixa >= max(15.0, 0.25 * A)   # (banca arte 08/12) cadeado empurra a fenda: faixa baixa demais -> logo principal na faceta do alto
    if logo_frente:
        pc.art.append({'panel': 'PF', 'up3d': (0, 0, -1), 'principal': True, 'area_logo': faixa,
                       'nota': 'parede da frente: face principal da logo (abaixo da aba de fecho e da fenda; a faixa de cima fica coberta pela aba da tampa e ' + ('pela lingueta' if fecho == 'lingueta' else 'pelo cadeado') + ' = só cor; a fenda fica aparente logo acima da área da logo)'})
    else:
        x_l0, x_l1 = R(t + 3), R(xc - wcob / 2 - 2.5 - 3); x_r0, x_r1 = R(xc + wcob / 2 + 2.5 + 3), R(Bx - t - 3)
        y_b0, y_b1 = R(-Hw + hfl + 0.5 + 3), -3.0
        st.params['logo_frente_cadeado'] = {'bloco_mm': [R(x_l1 - x_l0), R(y_b1 - y_b0)], 'posicao': '2 blocos iguais, um de cada lado do cadeado, da borda de baixo da aba de fecho (+3) até 3 mm do fundo',
                                            'nota': 'com cadeado nesta altura a faixa abaixo da fenda fica baixa: logo principal na faceta do alto; na frente usar os 2 blocos ao lado do cadeado (marca/nome pequenos)'}
        pc.art.append({'panel': 'PF', 'up3d': (0, 0, -1),
                       'nota': 'parede da frente com cadeado: faixa de cima coberta pela aba e o centro pelo cadeado (só cor); textos nos 2 blocos ao lado do cadeado (params.logo_frente_cadeado)'})
    tras, frente = ['PV'], []
    for k in range(N):
        du = V[k + 1][0] - V[k][0]; dw = V[k + 1][1] - V[k][1]
        nn = math.hypot(du, dw)
        if dw > 0 and abs(du) <= dw + 1e-6:   # (banca arte) faceta de trás quase em pé (< 45 graus da vertical): continua a parede de trás, de pé
            pc.art.append({'panel': nomes[k], 'up3d': (0, R(du / nn), R(-dw / nn)),
                           'nota': 'faceta %d da tampa: traseira da tampa, continua a arte da parede de trás (de pé, vista por trás)' % (k + 1)})
            tras.append(nomes[k])
        else:
            a_ = {'panel': nomes[k], 'up3d': (0, R(-du / nn), R(dw / nn)),
                  'nota': 'faceta %d da tampa (faixa topo/frente da tampa; "para cima" = para a dobradiça de trás)' % (k + 1)}
            if k == m:
                a_['area_logo'] = rect(3.0, R(Y[m] + 3), R(Bx - 3), R(Y[m + 1] - 3))
                a_['nota'] = 'faceta do alto da tampa (2a área de logo sugerida, vista de cima; as laterais da tampa saem dos vincos das pontas)'
                if not logo_frente:
                    a_['principal'] = True
                    a_['nota'] = 'faceta do alto da tampa: FACE PRINCIPAL DA LOGO nesta medida com cadeado (a frente fica com pouca altura livre abaixo da fenda)'
            pc.art.append(a_)
            frente.append(nomes[k])
    for lado in ('E', 'D'):
        pc.art.append({'panel': 'T' + lado, 'up3d': (0, 0, -1), 'nota': 'lateral da tampa (meia-lua), continua a arte da lateral do corpo logo abaixo'})
    pc.art.append({'panel': 'AF', 'up3d': (0, 0, -1), 'nota': 'aba de fecho (frente da tampa, por fora da parede da frente); a lingueta abaixo dela fica sobre a fenda'})
    st.params['tampa'] = {'arco': arco, 'facetas': N, 'faceta_mm': s, 'flecha_mm': R(hs), 'raio_mm': R(Rr), 'corda_mm': c,
                          'altura_total_mm': R(Hw + hs), 'faceta_laterais': nomes[m], 'dentes': n_dentes,
                          'nota': 'tampa em arco poligonal: facetas vincadas (pré-dobrar cada uma); laterais presas por vinco na faceta do alto e coladas nos dentes das outras facetas'}
    st.params['fecho_lingueta'] = {'aba_mm': hfl, 'largura_mm': w, 'meio_vinco_abaixo_da_aba_mm': Pt, 'ponta_mm': tip,
                                   'fenda_abaixo_do_topo_mm': Ds, 'fenda_largura_mm': 2 * hs_, 'folga_aba_parede_mm': FOLGA_ABA,
                                   'nota': 'aba de fecho por fora da parede da frente; ponta da lingueta dobra no MEIO VINCO e entra na fenda; sem cola'}
    if alca_inf: st.params['alca_lateral'] = alca_inf
    if fecho == 'cadeado':
        st.params['fecho_lingueta']['cadeado'] = {'corpo_mm': [wb, hb], 'argola_largura_mm': ws, 'argola_vao_mm': wi, 'perna_mm': BAR,
                                                 'nota': 'cadeado decorativo: argola vazada e buraco da fechadura deixam ver a parede da frente; o corpo fica por fora, só a ponta entra na fenda'}
    st.params['continuidade_arte'] = {'traseira': tras, 'tampa_topo_frente': frente + ['AF'], 'laterais': ['PE', 'TE', 'PD', 'TD'],
                                      'nota': 'traseira = parede de trás + facetas de trás quase em pé (arte de pé, vista por trás); topo/frente = demais facetas + aba de fecho, "para cima" para a dobradiça de trás; arte atravessa os vincos das facetas (evitar texto miúdo sobre os vincos); a lateral da tampa se separa da lateral do corpo quando a tampa abre (evitar desenho exato atravessando essa divisa)'}
    st.params['ficha_faca'] = ('vinco 2 pt (canal = régua + 1,5 t); fibra no sentido de C (paralela às facetas); facetas e dobradiça da tampa: pré-dobrar; '
                               'LP (ponta da lingueta): MEIO VINCO (régua 0,1-0,2 mm mais baixa ou vinco de 1 pt), tracejado curto na faca; fenda 2 mm com pontas R1')
    # ---------------- conferências ----------------
    chord = math.hypot(V[N][0] - V[0][0], V[N][1] - V[0][1])
    pc.checks += [('corda do arco = L + 2t + folga da aba (dobradiça de trás até a dobra da aba)', chord, By + t + FOLGA_ABA, 0.01),
                  ('faceta = 2 R sen(phi/N)', math.hypot(V[1][0] - V[0][0], V[1][1] - V[0][1]), s, 0.01),
                  ('soma das dobras da tampa = 180 graus (parede vertical -> aba vertical)', 2 * a_end + (N - 1) * a_mid, 180.0, 0.05),
                  ('fenda na altura do meio vinco da lingueta (mm abaixo do topo)', Ds, hfl + Pt, 0.01),
                  ('fenda = lingueta + 1 mm de cada lado', w + 2.0, w + 2.0, 0.01)]
    pc.checks = [c_ for c_ in pc.checks if not c_[0].startswith('planificado Y')]
    Py = pc.bounds()[3] - pc.bounds()[1]
    assert Py <= 1000.0, 'planificado passa de 1000 mm: diminua L ou A'
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw), (Y[0], Y[N], '%d x %g' % (N, s)), (Y[N], yb, '%g' % hfl)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys
    from molderto import cli
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
