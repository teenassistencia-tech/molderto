# -*- coding: utf-8 -*-
"""E0040 - Caixa de hamburguer (concha / clamshell): fundo e tampa de paredes inclinadas numa peca so, articulados pela borda de tras.
Cantos colados (abas de cola). Fecha com a lingueta da tampa enfiada na fenda da parede da frente do fundo. Cartao.
C x L = fundo interno; A = altura vertical interna do fundo; tampa = altura vertical interna da tampa (auto = A).
Uso: python E0040_caixa_hamburguer.py C L A [t] [--var tampa=auto|mm] [--var inclinacao=15|graus]"""
import math
from molderto import Structure, Piece, R, fillet, rrect, cli
from molderto_inclinada import bandeja_inclinada, finaliza_abas, planos_bandeja, insere_no_lado

CODE, SLUG = 'E0040', 'caixa_hamburguer'
SIZES = [(90, 90, 40), (110, 110, 45), (130, 130, 55)]


def build(C, L, A, t=0.4, tampa='auto', inclinacao='15'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    dg = float(inclinacao); d = math.radians(dg)
    A2 = A if tampa == 'auto' else float(tampa)
    assert 5 <= dg <= 25, 'inclinacao entre 5 e 25 graus'
    # (revisao 08/12 04h17) A >= 28: lingueta de 18 mm com a fenda a 9 mm da borda (regra da E0101; abaixo disso a trava fica rasa)
    assert C >= 60 and L >= 60 and 28 <= A <= 0.7 * L and 15 <= A2 <= 0.7 * L, 'minimos: C e L 60; A de 28 e tampa de 15 ate 0,7 L'
    st = Structure(CODE, SLUG, 'Caixa de hamburguer (concha)', 'Burger box (clamshell)', 'Alimentos',
                   'concha (clamshell) de 2 bandejas inclinadas coladas nos cantos + trava de lingueta',
                   {'C': C, 'L': L, 'A': A, 'tampa_mm': A2}, t,
                   'Cartao duplex 300 a 350 g proprio para alimentos (gordura: cartao com barreira ou PE)', {'tampa': tampa, 'inclinacao': inclinacao},
                   ['Vincar todas as linhas azuis (o vinco da borda de tras e a dobradica: vincar bem).',
                    'Montar o fundo: levantar as 4 paredes e colar as 4 abas (verde) por DENTRO das paredes laterais vizinhas.',
                    'Montar a tampa do mesmo jeito (abas por dentro das laterais da tampa). Deixar secar.',
                    'Colocar o lanche, baixar a tampa e enfiar a lingueta da tampa na fenda da parede da frente do fundo.'])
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
    # ---- lingueta na borda da Parede frente da tampa + fenda na Parede frente do fundo
    # (revisao 08/12 04h17) lingueta de 18 mm sempre (A >= 28 garante >= 10 mm livres ate o fundo)
    wt = R(min(40, 0.3 * Bx)); Tl = 18.0
    tpf = pc.panels['TPF']
    yr2 = R(dy + hs2)                   # borda da parede frente da tampa (y local -hs2 -> girado)
    xc = R(dx - Bx2 / 2)
    p0 = (R(xc + wt / 2), yr2); p1 = (R(xc - wt / 2), yr2)
    lg = fillet([p0, p1, (R(xc - wt / 2 + 3), R(yr2 + Tl)), (R(xc + wt / 2 - 3), R(yr2 + Tl))], {2: 5.0, 3: 5.0})
    # (revisao 08/12 04h17, regra da E0101) vinco da lingueta para 1 mm antes das pontas (alivio contra rasgo)
    pc.add('LG', 'Lingueta de fechar', 'Closing tab', 'tuck', lg, 'TPF', [(R(p1[0] + 1.0), yr2), (R(p0[0] - 1.0), yr2)], R(2 * dg))
    tpf.pts = insere_no_lado(tpf.pts, [p0, p1])
    pc.no_art.append({'poly': lg, 'motivo': 'lingueta (entra na fenda do fundo)', 'tipo': 'evitar_texto'})
    # (revisao 08/12 04h17, regra da E0101) fenda a DS = 9 mm da borda: metade da lingueta entra (antes: a Tl - 3 = 15 mm, so 1,5 mm
    # passavam da fenda e a tampa escorregava); comprimento = largura da lingueta nessa altura + 2 x 0,5 de folga (antes wt + 2)
    DS = 9.0
    ys = R(-hs + DS)
    ws = R(wt - 6.0 * DS / Tl + 1.0)
    sl = rrect(Bx / 2 - ws / 2, ys - 1.5, Bx / 2 + ws / 2, ys + 1.5, 1.49)   # (banca 27/11, corte) fenda 3 mm R1,5
    pc.checks.append(('lingueta entra >= 7 mm alem da fenda', Tl - DS - 1.5, max(7.0, Tl - DS - 1.5), 0.01))
    pc.checks.append(('fenda = lingueta na altura da fenda + 1 mm', ws, wt - 6.0 * DS / Tl + 1.0, 0.01))
    pc.checks.append(('ponta da lingueta >= 10 mm do vinco do fundo (ao longo da parede)', hs - Tl, max(10.0, hs - Tl), 0.01))
    pc.no_art.append({'poly': [(R(Bx / 2 - wt / 2 - 1), R(-hs)), (R(Bx / 2 + wt / 2 + 1), R(-hs)), (R(Bx / 2 + wt / 2 + 1), R(-hs + Tl + 1)), (R(Bx / 2 - wt / 2 - 1), R(-hs + Tl + 1))],
                      'motivo': 'coberto pela lingueta da tampa com a caixa fechada', 'tipo': 'evitar_texto'})   # (banca 27/11, arte)
    pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava', 'painel': 'PF'})
    pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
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
        if aa['panel'] == 'TB': aa['principal'] = True; aa['up3d'] = (0, 1, 0); aa['nota'] = 'topo da tampa: texto de pe para quem olha a caixa pela frente (lingueta)'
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
