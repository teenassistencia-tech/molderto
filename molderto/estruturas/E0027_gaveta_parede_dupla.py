# -*- coding: utf-8 -*-
"""E0027 - Caixa gaveta de laterais duplas: gaveta SEM COLA (bandeja FEFCO 0422 com frente dupla e recorte de dedo)
+ luva colada (tubo aberto nas 2 pontas). Micro-ondulado E (t 1,5) ou cartao 450 g (t 0,6). Mais firme que a E0006.
C x L x A = medida interna da gaveta (C = largura da frente, L = profundidade, A = altura).
Uso: python E0027_gaveta_parede_dupla.py C L A [t] [--var recorte=frente|ambas|nao] [--var dedo=sim|nao] [--var visor=nao|retangular|redondo]
(04/12 04h17) visor (janela) no Topo da luva para ver o produto: filme (acetato/PET) colado por DENTRO do Topo com 8 mm de sobra antes
de fechar o tubo; faixa da logo na FRENTE (perto da meia-lua), janela atras dela; mesma logica aprovada da E0006 + visor."""
import math
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, rect, cli
from molderto_ondulado import caixa_parede_dupla
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0027', 'gaveta_parede_dupla'
SIZES = [(120, 120, 40), (200, 150, 60), (300, 220, 80)]


def luva(Wgav, Dgav, Hgav, t, recorte, visor='nao', st=None):
    """Tubo ao longo da profundidade (eixo Y da faca). Wgav/Hgav/Dgav = gaveta por fora."""
    folga = 1.0 if t < 1 else 2.0
    pc = Piece('luva', 'Luva', 'Sleeve')
    Ws = R(Wgav + folga + 2 * t)       # vao = gaveta + folga; +t vinco a vinco; +t da aba de cola por dentro do Lado
    fa = R(folga + 0.3) if visor != 'nao' else folga   # (E0006 banca vinco) com visor: +0,3 na altura (filme + fita sob o Topo)
    Hs = R(Hgav + fa + t)
    Len = R(Dgav)
    G = R(max(8, min(18, Hs - t - 2)))
    # (banca r6: vinco) ondulado: a aba de cola (t) fica entre a Base e o Lado da emenda -> Base + t e Lado da emenda com altura cheia
    eb = R(t) if t >= 1 else 0.0
    Ws2 = R(Ws + eb); Hs2 = R(Hs if t >= 1 else Hs - t)
    x = [0, Ws, Ws + Hs, Ws + Hs + Ws2, Ws + Hs + Ws2 + Hs2]
    top = rect(0, 0, Ws, Len); cover = None
    if recorte != 'nao':     # meia-lua na ponta da frente do Topo (puxar); recorte=ambas tambem atras (empurrar)
        r = R(min(14, 0.18 * Ws, 0.3 * Len))
        cover = top
        top = recorte_meia_lua(top, Ws / 2, 0, r, 2.0)
        if recorte == 'ambas': top = recorte_meia_lua(top, Ws / 2, Len, r, 2.0)
    al = None
    nota_tp = 'topo da luva; texto de pe para quem olha a gaveta de frente (a frente da gaveta sai pela borda de baixo da faca)'
    if visor != 'nao':
        M = R((15.0 if Ws > 100 else 12.0) + (t if t >= 1 else 0.0))   # janela longe dos vincos (8 de sobra do filme + 4..7; +t no ondulado)
        rf = R(min(14, 0.18 * Ws, 0.3 * Len)) if recorte != 'nao' else 0.0
        rb = rf if recorte == 'ambas' else 0.0
        ya0 = R(rf + 6.0 if rf else 6.0)                   # faixa da logo na FRENTE (y pequeno = embaixo de quem le de frente)
        fl = R(max(20.0, 0.22 * Len))
        ya1 = R(ya0 + fl)
        y0w = R(max(ya1 + 4.0, M + 1.0, rf + 13.0)); y1w = R(Len - max(M + 4.0, rb + 16.0, 20.0 if Ws > 200 else 0.0))   # (banca vinco r1) boca de tras: a gaveta entra por ali -> filme +3 mm mais longe; ponte >= 20 em luva > 200 (transversal a onda)
        xw0, xw1 = M, R(Ws - M)
        assert xw1 - xw0 >= 20 and y1w - y0w >= 20, 'luva pequena demais para janela + faixa da logo (use visor=nao)'
        if visor == 'redondo':
            rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Ws / 2); cy = R((y0w + y1w) / 2)
            nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.01 / rr)))); nseg += (-nseg) % 4
            win = [(R(cx + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
        else:
            rc = 4.0 if t >= 1 else 3.0                    # ondulado: canto R4 (a onda nao rasga no canto)
            win = []
            for cx_, cy_, a0 in ((xw0 + rc, y0w + rc, 180), (xw1 - rc, y0w + rc, 270), (xw1 - rc, y1w - rc, 0), (xw0 + rc, y1w - rc, 90)):
                win += [(R(cx_ + rc * math.cos(math.radians(a0 + 7.5 * k))), R(cy_ + rc * math.sin(math.radians(a0 + 7.5 * k)))) for k in range(13)]
        gw = Polygon(win)
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        filme = gw.envelope.buffer(8.0, join_style=2)
        topo = Polygon(rect(0, 0, Ws, Len))
        ml = Point(Ws / 2, 0).buffer(rf, 32) if rf else Polygon()
        if rb: ml = ml.union(Point(Ws / 2, Len).buffer(rb, 32))
        dv = min(filme.bounds[0], Ws - filme.bounds[2])
        dboca = min(filme.bounds[1], Len - filme.bounds[3], filme.distance(ml) if rf else 99.0)
        pc.checks += [('filme do visor a >= 5 mm das bocas e da meia-lua (medido %.2f mm)' % dboca, bool(dboca >= 5.0 - 0.01), True, 0),
                      ('filme do visor a >= 4 mm dos vincos (+t no ondulado) (medido %.2f mm)' % dv, bool(dv >= 4.0 + (t if t >= 1 else 0) - 0.01), True, 0),
                      ('filme do visor dentro do Topo', topo.contains(filme), True, 0),
                      ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0),
                      ('janela nao encosta na faixa da logo', bool(y0w >= ya1 + 4.0 - 0.01), True, 0)]
        al = rect(R(6.0 + (t if t >= 1 else 0)), ya0, R(Ws - 6.0 - (t if t >= 1 else 0)), ya1)
        nota_tp = ('topo da luva; texto de pe para quem olha a gaveta de frente; logo/nome na faixa da FRENTE (junto da meia-lua), '
                   'o produto aparece pela janela atras dela (o que fica dentro da gaveta aparece; arte do fundo da gaveta nao aparece). '
                   'Centralize a logo na faixa e deixe respiro: a janela comeca 4 mm acima da faixa.')
        if st is not None:
            gx0, gy0, gx1, gy1 = gw.bounds
            st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus).')
            st.montagem.insert(4, 'Visor: ANTES de fechar a luva, colar o filme (acetato/PET 0,15 a 0,2 mm, %.1f x %.1f mm = janela + 8 mm de cada lado, cantos chanfrados 2 mm) por DENTRO do Topo, centrado na janela, cola so na sobra (fita dupla face ou hot-melt em filete; no ondulado a cola PVA demora a pegar); o filme fica a 5 mm ou mais das bocas e da meia-lua.' % (gx1 - gx0 + 16, gy1 - gy0 + 16))
            st.params['visor_mm'] = '%.1f x %.1f' % (gx1 - gx0, gy1 - gy0)
            st.params['filme_visor_mm'] = '%.1f x %.1f' % (gx1 - gx0 + 16, gy1 - gy0 + 16)
    pc.add('TP', 'Topo', 'Top', 'face', top, cover=cover)
    pc.add('S1', 'Lado direito', 'Right side', 'face', rect(x[1], 0, x[2], Len), 'TP', [(x[1], 0), (x[1], Len)], 90)
    pc.add('BS', 'Base', 'Bottom', 'face', rect(x[2], 0, x[3], Len), 'S1', [(x[2], 0), (x[2], Len)], 90)
    pc.add('S2', 'Lado esquerdo (emenda)', 'Left side (seam)', 'face', rect(x[3], 0, x[4], Len), 'BS', [(x[3], 0), (x[3], Len)], 90)
    m = 1.0 if t < 1 else R(t + 1.0)
    ch = R(min(4, G * 0.3, Len * 0.1))
    gp = [(0, m), (-G, m + ch), (-G, Len - m - ch), (0, Len - m)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'TP', [(0, m), (0, Len - m)], 90)
    gc = cola_recuada(gp, [(0, m), (0, Len - m)], 2.0 if t < 1 else R(t + 1.0))
    pc.glue.append({'panel': 'COLA', 'target': 'S2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro do Lado esquerdo (emenda). Ondulado: cola PVA ou hot-melt.'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Ws, 0, Len, -Hs, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    pc.art += [dict({'panel': 'TP', 'up3d': (0, 1, 0), 'principal': True, 'nota': nota_tp}, **({'area_logo': al} if al else {})),
               {'panel': 'S1', 'up3d': (0, 0, 1)}, {'panel': 'S2', 'up3d': (0, 0, 1)}, {'panel': 'BS', 'up3d': (0, -1, 0), 'nota': 'base (por baixo)'}]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Ws), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Ws2), (x[3], x[4], '%g' % Hs2)]
    pc.cotas_v = [(0, Len, '%g' % Len)]
    pc.checks += [('vao da luva na largura = gaveta por fora + folga (+t da aba de cola)', Ws - 2 * t, Wgav + folga, 0.01),
                  ('vao da luva na altura = gaveta por fora + folga' + (' (+0,3 com visor)' if visor != 'nao' else ''), Hs - t, Hgav + fa, 0.01),
                  ('planificado da luva = G + 2Ws + 2Hs - t (+2t em ondulado)', x[4] + G, G + 2 * Ws + 2 * Hs - t + (2 * t if t >= 1 else 0), 0.01)]
    return pc


def build(C, L, A, t=1.5, recorte='frente', dedo='sim', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    assert C >= 70 and L >= 60 and A >= 25, 'minimos: C 70, L 60, A 25 mm'
    assert L >= 0.9 * A, 'gaveta muito alta para a profundidade (as orelhas nao cabem): use L >= 0,9 A'
    st = Structure(CODE, SLUG, 'Caixa gaveta de laterais duplas (gaveta sem cola + luva)', 'Drawer box with double-wall glueless tray and sleeve', 'Gaveta',
                   'gaveta FEFCO 0422 (frente dupla) + luva colada',
                   {'C': C, 'L': L, 'A': A}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)', dict({'recorte': recorte, 'dedo': dedo}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar todas as linhas azuis das duas pecas; vincos duplos (faixa entre 2 vincos) com regua dupla. Onda paralela aos vincos das laterais.',
                    'GAVETA: levantar Frente e Verso, dobrar as 4 orelhas para dentro; levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas.',
                    'Rolar a Frente interna para dentro e encaixar as linguetas (o recorte de dedo das 3 camadas fica alinhado). Nenhuma cola na gaveta.',
                    'LUVA: passar cola na aba de cola e fechar o tubo (a aba gruda por dentro do Lado esquerdo).',
                    'Deslizar a gaveta na luva com a Frente do lado da meia-lua (borda de baixo da faca da luva); assim a logo do topo fica de pe.'] +
                   (['Sem recorte de dedo: a gaveta sai empurrando pelo fundo aberto da luva (ou cole uma fita de puxar de 10 mm sob a gaveta).'] if dedo == 'nao' and recorte == 'nao' else []))
    g = Piece('gaveta', 'Gaveta', 'Drawer')
    i = caixa_parede_dupla(g, C, L, A, t, rolar=('E', 'D', 'F'), tampa=False, dedo=(dedo != 'nao'), folga=0.5)
    Bx, By, H, Hi, wE, wF = i['Bx'], i['By'], i['H'], i['Hi'], i['wE'], i['wF']
    g.panels['B'].pt = 'Fundo da gaveta (por baixo)'
    # arte: com a gaveta fechada so a Frente aparece; o resto fica dentro da luva
    novas = []
    for a in g.art:
        k = a['panel']
        if k == 'PF':
            a['principal'] = False; a['nota'] = 'frente da gaveta (aparece com a caixa fechada)'; novas.append(a)
        elif k in ('PFI', 'PEI', 'PDI'):
            novas.append(a)
        elif k in ('PE', 'PD', 'PV'):
            g.so_cor.append(k)
        else:   # fundo: escondido na luva
            g.no_art.append({'poly': g.panels[k].pts, 'motivo': 'fundo da gaveta fica dentro da luva (so cor)', 'tipo': 'evitar_texto'})
    g.art = novas
    g.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H - wE, -H, '%g' % wE), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + wE, '%g' % wE), (Bx + H + wE, Bx + H + wE + Hi, '%g' % Hi)]
    g.cotas_v = [(-H - wF - Hi, -H - wF, '%g' % Hi), (-H - wF, -H, '%g' % wF), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + H, '%g' % H)]
    lv = luva(R(Bx + t), R(By + t), R(H + t), t, recorte, visor=visor, st=st)
    st.pieces += [lv, g]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
