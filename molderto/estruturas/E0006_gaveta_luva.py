# -*- coding: utf-8 -*-
"""E0006 - Caixa gaveta (luva + gaveta, tipo caixa de fosforo / sleeve and tray). Cartao.
2 pecas: a GAVETA e uma bandeja de 4 cantos colados; a LUVA e um tubo colado, aberto nas duas pontas.
C x L x A = medida interna da gaveta. Uso: python E0006_gaveta_luva.py C L A [t] [--var recorte=nao]"""
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0006', 'gaveta_luva'
SIZES = [(80, 50, 25), (120, 80, 35), (200, 120, 50)]


def luva(C, L, A, t, recorte, folga=1.0):
    pc = Piece('luva', 'Luva', 'Sleeve')
    Wi = L + 2 * t + folga; Hi = A + t + folga         # vao interno = gaveta por fora + folga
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
    pc.art += [{'panel': 'TP', 'up3d': (-1, 0, 0), 'principal': True, 'nota': 'leitura com o comprimento na horizontal'},
               {'panel': 'S1', 'up3d': (0, 0, 1)}, {'panel': 'S2', 'up3d': (0, 0, 1)}, {'panel': 'BS', 'up3d': (-1, 0, 0)}]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Ws), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Ws), (x[3], x[4], '%g' % (Hs - t))]
    pc.cotas_v = [(0, Len, '%g' % Len)]
    pc.checks += [('vao da luva na largura = gaveta por fora (L + 2t) + folga + 1t da aba de cola', Ws - t, L + 2 * t + folga + t, 0.01),
                  ('vao da luva na altura = gaveta por fora (A + t) + folga', Hs - t, A + t + folga, 0.01),
                  ('comprimento da luva = gaveta por fora (C + 4t)', Len, C + 4 * t, 0.01),
                  ('planificado da luva = G + 2Ws + 2Hs - t', x[4] + G, G + 2 * Ws + 2 * Hs - t, 0.01)]
    return pc


def build(C, L, A, t=0.4, recorte='meia_lua'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 25 and A >= 12, 'minimos: C 40, L 25, A 12 mm'
    st = Structure(CODE, SLUG, 'Caixa gaveta (luva + gaveta)', 'Sleeve and tray box (matchbox style)', 'Gaveta', 'tipo caixa de fosforo (ECMA B/F)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {'recorte': recorte},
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
    st.pieces += [luva(C, L, A, t, recorte), g]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
