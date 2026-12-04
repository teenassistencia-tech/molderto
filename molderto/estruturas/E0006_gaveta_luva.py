# -*- coding: utf-8 -*-
"""E0006 - Caixa gaveta (luva + gaveta, tipo caixa de fosforo / sleeve and tray). Cartao.
2 pecas: a GAVETA e uma bandeja de 4 cantos colados; a LUVA e um tubo colado, aberto nas duas pontas.
C x L x A = medida interna da gaveta. Uso: python E0006_gaveta_luva.py C L A [t] [--var recorte=nao] [--var visor=nao|retangular|redondo]
(04/12 03h17) visor (janela) no Topo da luva para ver o produto dentro da gaveta: filme (acetato/PET) colado por DENTRO do Topo com 8 mm
de sobra antes de fechar o tubo; faixa da logo a esquerda da janela (leitura com o comprimento na horizontal)."""
import math
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0006', 'gaveta_luva'
SIZES = [(80, 50, 25), (120, 80, 35), (200, 120, 50)]


def luva(C, L, A, t, recorte, folga=1.0, visor='nao', st=None):
    pc = Piece('luva', 'Luva', 'Sleeve')
    fa = 1.3 if visor != 'nao' else folga               # (04/12, banca vinco r1) com visor: +0,3 na altura (filme + fita ~0,3 mm sob o Topo)
    Wi = L + 2 * t + folga; Hi = A + t + fa             # vao interno = gaveta por fora + folga
    Ws = R(Wi + 2 * t); Hs = R(Hi + t); Len = R(C + 4 * t)   # +1t na largura: a aba de cola fica por dentro do Lado
    G = R(max(6, min(15, Hs - t - 2)))
    x = [0, Ws, Ws + Hs, 2 * Ws + Hs, 2 * Ws + 2 * Hs - t]
    top = rect(0, 0, Ws, Len); cover = None
    if recorte != 'nao':
        r = R(min(10, 0.18 * Ws))
        pg = Polygon(top).difference(Point(Ws / 2, 0).buffer(r, 16)).difference(Point(Ws / 2, Len).buffer(r, 16))
        cover = top; top = [(R(a), R(b)) for a, b in pg.exterior.coords[:-1]]
        for yy in (0, Len):
            pc.no_art.append({'poly': [(R(a), R(b)) for a, b in Point(Ws / 2, yy).buffer(r, 16).intersection(Polygon(cover)).exterior.coords[:-1]], 'motivo': 'recorte meia-lua (vazado)', 'tipo': 'proibido'})
    al = None; nota_tp = 'leitura com o comprimento na horizontal'
    if visor != 'nao':
        M = 15.0 if Ws > 100 else 12.0                     # janela a >= 12 mm dos vincos (8 de sobra + 4); ponte 15 em luva larga (banca vinco r1: Topo nao afunda)
        rm = R(min(10, 0.18 * Ws)) if recorte != 'nao' else 0.0
        my = R(max(M + 1.0, rm + 13.0))                    # (banca vinco r1) filme a >= 5 mm da boca e da meia-lua: +-1 mm de colocacao manual sem enroscar a gaveta
        ya0 = R(rm + 6.0 if recorte != 'nao' else 6.0)     # faixa da logo a esquerda (y pequeno = esquerda de quem le)
        fl = R(max(20.0, 0.28 * Len))
        ya1 = R(ya0 + fl); y0w = R(max(ya1 + 4.0, my)); y1w = R(Len - my)
        xw0, xw1 = M, R(Ws - M)
        assert xw1 - xw0 >= 20 and y1w - y0w >= 20, 'luva pequena demais para janela + faixa da logo (minimo L ~ 42 e C ~ 75; use visor=nao)'
        if visor == 'redondo':
            rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Ws / 2); cy = R((y0w + y1w) / 2)
            nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.01 / rr)))); nseg += (-nseg) % 4   # flecha <= 0,01; pontos em 0/90/180/270
            win = [(R(cx + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
        else:
            win = []                                       # (banca corte r1/r2) canto R3 com 12 segmentos (flecha < 0,01 mm); o fillet da biblioteca limita a 5
            for cx_, cy_, a0 in ((xw0 + 3, y0w + 3, 180), (xw1 - 3, y0w + 3, 270), (xw1 - 3, y1w - 3, 0), (xw0 + 3, y1w - 3, 90)):
                win += [(R(cx_ + 3.0 * math.cos(math.radians(a0 + 7.5 * k))), R(cy_ + 3.0 * math.sin(math.radians(a0 + 7.5 * k)))) for k in range(13)]
        gw = Polygon(win)
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        filme = gw.envelope.buffer(8.0, join_style=2)
        mlua = Point(Ws / 2, 0).buffer(rm, 16).union(Point(Ws / 2, Len).buffer(rm, 16)) if rm else Polygon()
        dmin = min(filme.exterior.distance(Polygon(rect(0, 0, Ws, Len)).exterior), filme.distance(mlua) if rm else 99.0)
        dboca = min(filme.bounds[1], Len - filme.bounds[3], filme.distance(mlua) if rm else 99.0)
        pc.checks.append(('filme do visor a >= 5 mm das bocas e da meia-lua (medido %.2f mm)' % dboca, bool(dboca >= 5.0 - 0.01), True, 0))
        pc.checks += [('filme do visor (janela + 8) a >= 4 mm dos vincos e >= 5 mm das bocas e da meia-lua (medido %.2f mm)' % dmin, bool(dmin >= 4.0 - 0.01), True, 0),
                      ('filme do visor dentro do Topo', Polygon(rect(0, 0, Ws, Len)).contains(filme), True, 0),
                      ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0)]
        al = rect(6.0, ya0, R(Ws - 6.0), ya1)
        nota_tp = ('leitura com o comprimento na horizontal; logo/nome na faixa da ESQUERDA, o produto aparece pela janela da direita '
                   '(o que fica dentro da gaveta aparece; arte do fundo da gaveta nao aparece)')
        if st is not None:
            gx0, gy0, gx1, gy1 = gw.bounds
            st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus).')
            st.montagem.insert(2, 'Visor: ANTES de fechar a luva, colar o filme (acetato/PET 0,1 a 0,15 mm, %.1f x %.1f mm = janela + 8 mm de cada lado, cantos chanfrados 2 mm) por DENTRO do Topo, centrado na janela, cola so na sobra (fita dupla face fina ou cola PVA/hot-melt em filete); o filme fica a 5 mm das bocas e da meia-lua (mais perto a gaveta enrosca na borda do filme).' % (gx1 - gx0 + 16, gy1 - gy0 + 16))
            st.params['visor_mm'] = '%.1f x %.1f' % (gx1 - gx0, gy1 - gy0)
            st.params['filme_visor_mm'] = '%.1f x %.1f' % (gx1 - gx0 + 16, gy1 - gy0 + 16)
    pc.add('TP', 'Topo', 'Top', 'face', top, cover=cover)
    pc.add('S1', 'Lado frente', 'Front side', 'face', rect(x[1], 0, x[2], Len), 'TP', [(x[1], 0), (x[1], Len)], 90)
    pc.add('BS', 'Base', 'Bottom', 'face', rect(x[2], 0, x[3], Len), 'S1', [(x[2], 0), (x[2], Len)], 90)
    pc.add('S2', 'Lado verso (emenda)', 'Back side (seam)', 'face', rect(x[3], 0, x[4], Len), 'BS', [(x[3], 0), (x[3], Len)], 90)
    ch = R(min(4, G * 0.3))
    gp = [(0, 1.0), (-G, 1.0 + ch), (-G, Len - 1.0 - ch), (0, Len - 1.0)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'TP', [(0, 1.0), (0, Len - 1.0)], 90)
    gc = cola_recuada(gp, [(0, 1.0), (0, Len - 1.0)])
    pc.glue.append({'panel': 'COLA', 'target': 'S2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro do Lado verso'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Ws, 0, Len, -Hs, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    pc.art += [dict({'panel': 'TP', 'up3d': (-1, 0, 0), 'principal': True, 'nota': nota_tp}, **({'area_logo': al} if al else {})),
               {'panel': 'S1', 'up3d': (0, 0, 1)}, {'panel': 'S2', 'up3d': (0, 0, 1)}, {'panel': 'BS', 'up3d': (-1, 0, 0)}]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Ws), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Ws), (x[3], x[4], '%g' % (Hs - t))]
    pc.cotas_v = [(0, Len, '%g' % Len)]
    pc.checks += [('vao da luva na largura = gaveta por fora (L + 2t) + folga + 1t da aba de cola', Ws - t, L + 2 * t + folga + t, 0.01),
                  ('vao da luva na altura = gaveta por fora (A + t) + folga' + (' (1,3 com visor)' if visor != 'nao' else ''), Hs - t, A + t + fa, 0.01),
                  ('comprimento da luva = gaveta por fora (C + 4t)', Len, C + 4 * t, 0.01),
                  ('planificado da luva = G + 2Ws + 2Hs - t', x[4] + G, G + 2 * Ws + 2 * Hs - t, 0.01)]
    return pc


def build(C, L, A, t=0.4, recorte='meia_lua', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 25 and A >= 12, 'minimos: C 40, L 25, A 12 mm'
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    st = Structure(CODE, SLUG, 'Caixa gaveta (luva + gaveta)', 'Sleeve and tray box (matchbox style)', 'Gaveta', 'tipo caixa de fosforo (ECMA B/F)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', dict({'recorte': recorte}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar todas as linhas azuis das duas pecas.',
                    'GAVETA: levantar as 4 paredes; passar cola nas 4 abas e grudar cada uma por dentro da parede esquerda/direita.',
                    'LUVA: passar cola na aba de cola e fechar o tubo; a aba gruda por dentro do Lado.',
                    'Deslizar a gaveta para dentro da luva.'])
    g = Piece('gaveta', 'Gaveta', 'Tray')
    bandeja(g, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo da gaveta (por baixo)', 'Tray base (underside)'))
    # (revisao geral 26/11, banca de arte) com a gaveta fechada so as pontas (PE/PD) aparecem pelas bocas da luva; fundo e laterais longas ficam dentro
    novas = []
    for a in g.art:
        k = a['panel']
        if k in ('PE', 'PD'):
            a['nota'] = 'ponta da gaveta (aparece pela boca da luva)'; novas.append(a)
        elif k in ('PF', 'PV'):
            g.so_cor.append(k)
        else:
            g.no_art.append({'poly': g.panels[k].pts, 'motivo': 'fundo da gaveta fica dentro da luva (so cor)', 'tipo': 'evitar_texto'})
    g.art = novas
    st.pieces += [luva(C, L, A, t, recorte, visor=visor, st=st), g]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
