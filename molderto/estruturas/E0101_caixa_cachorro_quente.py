# -*- coding: utf-8 -*-
"""E0101 - Caixa de cachorro-quente (concha alongada / hot dog clamshell): fundo e tampa de paredes inclinadas numa peca so,
articulados pela borda de tras (lado comprido). Cantos colados. Fecha com 1 ou 2 linguetas da tampa em fendas da parede da frente.
Respiro opcional (fendas de vapor na tampa, junto da dobradica). Mesma construcao da E0040 (molderto_inclinada). Cartao.
C = comprimento interno (lado da dobradica); L = largura interna; A = altura vertical interna do fundo; tampa = altura da tampa (auto = A).
Uso: python E0101_caixa_cachorro_quente.py C L A [t] [--var travas=auto|1|2] [--var respiro=nao|sim] [--var tampa=auto|mm] [--var inclinacao=12|graus]"""
import math
from molderto import Structure, Piece, R, fillet, rrect, cli
from molderto_inclinada import bandeja_inclinada, finaliza_abas, planos_bandeja, insere_no_lado

CODE, SLUG = 'E0101', 'caixa_cachorro_quente'
SIZES = [(160, 60, 40), (200, 70, 45), (260, 80, 50)]


def build(C, L, A, t=0.4, travas='auto', respiro='nao', tampa='auto', inclinacao='12'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    dg = float(inclinacao); d = math.radians(dg)
    A2 = A if tampa == 'auto' else float(tampa)
    assert 5 <= dg <= 20, 'inclinacao entre 5 e 20 graus'
    assert 120 <= C <= 320 and 50 <= L <= 120 and C >= 1.8 * L, 'C 120 a 320, L 50 a 120 e C >= 1,8 L (caixa alongada; mais curta use a E0040)'
    # (banca 08/12 03h17, corte) A >= 38: lingueta de 18 mm com a fenda a 9 mm (abaixo disso a trava fica rasa)
    assert 38 <= A <= 0.75 * L and 15 <= A2 <= 0.75 * L, 'A de 38 e tampa de 15 ate 0,75 L'
    assert travas in ('auto', '1', '2') and respiro in ('nao', 'sim')
    nt = (2 if C >= 150 else 1) if travas == 'auto' else int(travas)
    st = Structure(CODE, SLUG, 'Caixa de cachorro-quente (concha alongada)', 'Hot dog box (long clamshell)', 'Alimentos',
                   'hot dog clamshell: 2 bandejas inclinadas coladas nos cantos (concha, como E0040) articuladas no lado comprido + 1 ou 2 linguetas em fendas; respiro opcional',
                   {'C': C, 'L': L, 'A': A, 'tampa_mm': A2, 'travas': nt}, t,
                   'Cartao duplex/triplex 300 a 350 g proprio para alimentos (gordura e molho: cartao com barreira ou PE)', {'travas': travas, 'respiro': respiro, 'tampa': tampa, 'inclinacao': inclinacao},
                   ['Vincar todas as linhas azuis (o vinco da borda de tras e a dobradica: vincar bem).',
                    'Montar o fundo: levantar as 4 paredes e colar as 4 abas (verde) por DENTRO das paredes laterais vizinhas.',
                    'Montar a tampa do mesmo jeito (abas por dentro das laterais da tampa). Deixar secar.',
                    'Colocar o cachorro-quente, baixar a tampa e enfiar ' + ('as 2 linguetas da tampa nas 2 fendas' if nt == 2 else 'a lingueta da tampa na fenda') + ' da parede da frente do fundo.'] +
                   (['Respiro: as fendas da tampa deixam sair o vapor (o pao nao amolece).'] if respiro == 'sim' else []))
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx = R(C + 3 * t); By = R(L + t); Hw = R(A + t / 2); Hw2 = R(A2 + t / 2)
    a = R(Hw * math.tan(d)); a2 = R(Hw2 * math.tan(d))
    # ---- fundo (vista por baixo: esquerda/direita trocadas na faca)
    ib = bandeja_inclinada(pc, Bx, By, Hw, dg, t, nomes={'PE': ('Parede direita (fundo)', 'Right wall (base)'), 'PD': ('Parede esquerda (fundo)', 'Left wall (base)'),
                                                         'PF': ('Parede frente (fundo)', 'Front wall (base)'), 'PV': ('Parede verso (fundo)', 'Back wall (base)')},
                           borda_livre=('PF', 'PE', 'PD'))
    hs = ib['hs']
    # ---- tampa: montada numa peca temporaria, girada 180 graus e presa pela borda de tras
    Bx2 = R(Bx + 2 * a - 2 * a2); By2 = R(By + 2 * a - 2 * a2)
    tmp = Piece('t', 't', 't')
    it = bandeja_inclinada(tmp, Bx2, By2, Hw2, dg, t, pre='T', base_nome=('Tampa', 'Lid'),
                           nomes={'PE': ('Parede esquerda (tampa)', 'Left wall (lid)'), 'PD': ('Parede direita (tampa)', 'Right wall (lid)'),
                                  'PF': ('Parede frente (tampa)', 'Front wall (lid)'), 'PV': ('Parede verso (tampa)', 'Back wall (lid)')},
                           borda_livre=('PF', 'PE', 'PD'))
    hs2 = it['hs']
    dx = R(Bx + a - a2); dy = R(By + hs + By2 + hs2)
    T = lambda p: (R(dx - p[0]), R(dy - p[1]))
    for k, p in tmp.panels.items():
        p.pts = [T(q) for q in p.pts]
        if p.axis: p.axis = [T(q) for q in p.axis]
        if p.cover: p.cover = [T(q) for q in p.cover]
        pc.panels[k] = p
    it['tabs'] = [(pid, w, tg, (T(e[0]), T(e[1])), [T(q) for q in tp]) for pid, w, tg, e, tp in it['tabs']]
    for aa in tmp.art: pc.art.append(aa)
    # re-enraiza: Parede verso da tampa presa na borda da Parede verso do fundo; Tampa presa na Parede verso da tampa
    rim = [(R(t - a), R(By + hs)), (R(Bx - t + a), R(By + hs))]
    tpv = pc.panels['TPV']; tb = pc.panels['TB']
    tb.parent, tb.axis, tb.angle = 'TPV', list(tpv.axis), tpv.angle
    tpv.parent, tpv.axis, tpv.angle = 'PV', rim, R(2 * dg)
    # ---- linguetas na borda da Parede frente da tampa + fendas na Parede frente do fundo (1 no centro ou 2 a 1/4 e 3/4)
    wt = R(min(40, 0.3 * Bx)) if nt == 1 else R(min(32, 0.16 * Bx))
    Tl = R(max(12, min(18, 0.45 * hs)))
    tpf = pc.panels['TPF']
    yr2 = R(dy + hs2)                   # borda da parede frente da tampa (y local -hs2 -> girado)
    offs = [0.0] if nt == 1 else [-0.25 * Bx, 0.25 * Bx]
    novos = []
    for k, o in enumerate(offs):
        xc = R(dx - Bx2 / 2 + o)
        p0 = (R(xc + wt / 2), yr2); p1 = (R(xc - wt / 2), yr2)
        lg = fillet([p0, p1, (R(xc - wt / 2 + 3), R(yr2 + Tl)), (R(xc + wt / 2 - 3), R(yr2 + Tl))], {2: 5.0, 3: 5.0})
        lid_ = 'LG' if nt == 1 else 'LG%d' % (k + 1)
        # (banca 08/12 03h17, vinco) vinco da lingueta para 1 mm antes das pontas (alivio contra rasgo)
        pc.add(lid_, 'Lingueta de fechar' + ('' if nt == 1 else ' %d' % (k + 1)), 'Closing tab' + ('' if nt == 1 else ' %d' % (k + 1)), 'tuck', lg, 'TPF', [(R(p1[0] + 1.0), yr2), (R(p0[0] - 1.0), yr2)], R(2 * dg))
        novos += [p0, p1]
        pc.no_art.append({'poly': lg, 'motivo': 'lingueta (entra na fenda do fundo)', 'tipo': 'evitar_texto'})
        xs = R(Bx / 2 - o)              # a tampa gira 180 graus: lingueta em +o cai na fenda em -o
        # (banca 08/12 03h17, vinco + corte) fenda a DS = 9 mm da borda: metade da lingueta (9 de 18 mm) entra; comprimento = largura
        # da lingueta nessa altura + 2 x 0,5 de folga (antes: a 15 mm da borda e wt + 2 -> so 3 mm entravam e a tampa escorregava)
        DS = 9.0
        ys = R(-hs + DS)
        ws = R(wt - 6.0 * DS / Tl + 1.0)
        sl = rrect(xs - ws / 2, ys - 1.5, xs + ws / 2, ys + 1.5, 1.49)
        pc.checks.append(('lingueta entra >= 7 mm alem da fenda (%d)' % (k + 1), Tl - DS - 1.5, max(7.0, Tl - DS - 1.5), 0.01))
        pc.checks.append(('fenda = lingueta na altura da fenda + 1 mm (%d)' % (k + 1), ws, wt - 6.0 * DS / Tl + 1.0, 0.01))
        pc.no_art.append({'poly': [(R(xs - wt / 2 - 1), R(-hs)), (R(xs + wt / 2 + 1), R(-hs)), (R(xs + wt / 2 + 1), R(-hs + Tl + 1)), (R(xs - wt / 2 - 1), R(-hs + Tl + 1))],
                          'motivo': 'coberto pela lingueta da tampa com a caixa fechada', 'tipo': 'evitar_texto'})
        pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava' + ('' if nt == 1 else ' %d' % (k + 1)), 'painel': 'PF'})
        pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
    tpf.pts = insere_no_lado(tpf.pts, novos)
    pc.checks.append(('fendas dentro da parede da frente (margem 6 mm das pontas)', min(Bx / 2 - abs(o) - wt / 2 - 1 for o in offs), max(6.0, min(Bx / 2 - abs(o) - wt / 2 - 1 for o in offs)), 0.01))
    # ---- respiro: fendas de vapor na tampa, junto da dobradica (lado de tras), fora da faixa da logo
    if respiro == 'sim':
        nv = 3 if Bx >= 180 else 2
        yb = R(dy - By2)                 # borda de tras do topo da tampa (dobradica com a parede verso da tampa)
        lv = R(min(14.0, 0.22 * By2))
        y0v = R(yb + 7.0)
        for k in range(nv):
            xv = R(dx - Bx2 / 2 + (k - (nv - 1) / 2) * min(45.0, Bx2 / (nv + 1)))
            vv = rrect(xv - 2.0, y0v, xv + 2.0, y0v + lv, 1.99)
            pc.extra_cuts.append({'pts': vv, 'closed': True, 'nome': 'respiro %d' % (k + 1), 'painel': 'TB'})
            pc.no_art.append({'poly': vv, 'motivo': 'respiro (fenda de vapor)', 'tipo': 'proibido'})
        # (banca 08/12 03h17, arte) faixa da logo = largura toda da area segura do topo, de 3 mm alem dos respiros ate a margem da frente
        logo_resp = [(R(dx - Bx2 + 3.5), R(y0v + lv + 3.0)), (R(dx - 3.5), R(y0v + lv + 3.0)), (R(dx - 3.5), R(dy - 3.5)), (R(dx - Bx2 + 3.5), R(dy - 3.5))]
    else:
        logo_resp = None
    finaliza_abas(pc, [ib, it])
    # ---- caixa montada (referencial da faca: fundo em z = 0, caixa para z < 0)
    c, s = math.cos(d), math.sin(d)
    pl, fc = planos_bandeja(Bx, By, Hw, dg)
    zr = -Hw; zt = -(Hw + Hw2)
    pl.update({'TB': ((0, 0, -1.0), R(Hw + Hw2)),
               'TPF': ((0, -c, -s), R(c * a + s * Hw)), 'TPV': ((0, c, -s), R(c * (By + a) + s * Hw)),
               'TPE': ((-c, 0, -s), R(c * a + s * Hw)), 'TPD': ((c, 0, -s), R(c * (Bx + a) + s * Hw))})
    pl = {k: (tuple(R(x) for x in n), dd) for k, (n, dd) in pl.items()}
    x0, x1, y0, y1 = -a, Bx + a, -a, By + a
    u0, u1, v0, v1 = -a + a2, Bx + a - a2, -a + a2, By + a - a2
    fc.update({'TB': [(u0, v0, zt), (u1, v0, zt), (u1, v1, zt), (u0, v1, zt)],
               'TPF': [(x0, y0, zr), (x1, y0, zr), (u1, v0, zt), (u0, v0, zt)],
               'TPV': [(x0, y1, zr), (x1, y1, zr), (u1, v1, zt), (u0, v1, zt)],
               'TPE': [(x0, y0, zr), (x0, y1, zr), (u0, v1, zt), (u0, v0, zt)],
               'TPD': [(x1, y0, zr), (x1, y1, zr), (u1, v1, zt), (u1, v0, zt)]})
    fc = {k: [tuple(R(q) for q in p) for p in v] for k, v in fc.items()}
    pc.box = {'bbox': (R(x0), R(x1), R(y0), R(y1), R(zt), 0), 'faces': [], 'planos3d': pl, 'faces3d': fc}
    # ---- arte: tampa = face principal (logo); fundo por baixo
    for aa in pc.art:
        if aa['panel'] == 'TB' and logo_resp: aa['area_logo'] = logo_resp
        if aa['panel'] == 'TB': aa['principal'] = True; aa['up3d'] = (0, 1, 0); aa['nota'] = 'topo da tampa: texto de pe para quem olha a caixa pela frente (linguetas)' + ('; respiro junto da dobradica (atras)' if respiro == 'sim' else '')
        if aa['panel'] == 'B': aa['nota'] = 'face de BAIXO da caixa'
    pc.checks += [('fundo vinco a vinco C = C + 3t', Bx, C + 3 * t, 0.01), ('fundo vinco a vinco L = L + t', By, L + t, 0.01),
                  ('borda da tampa = borda do fundo (C)', Bx2 + 2 * a2, Bx + 2 * a, 0.01), ('borda da tampa = borda do fundo (L)', By2 + 2 * a2, By + 2 * a, 0.01)]
    pc.cotas_h = [(-hs, 0, '%.1f' % hs), (0, Bx, '%.1f' % Bx), (Bx, Bx + hs, '%.1f' % hs)]
    pc.cotas_v = [(-hs, 0, '%.1f' % hs), (0, By, '%.1f' % By), (By, By + hs, '%.1f' % hs), (By + hs, By + hs + hs2, '%.1f' % hs2),
                  (By + hs + hs2, dy, '%.1f' % By2), (dy, dy + hs2, '%.1f' % hs2)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
