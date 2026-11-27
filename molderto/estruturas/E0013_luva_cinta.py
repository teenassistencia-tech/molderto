# -*- coding: utf-8 -*-
"""E0013 - Luva / cinta (tubo colado aberto nas 2 pontas) para vestir caixa, sabonete, bandeja ou kit. Cartao.
C = comprimento da luva (largura da cinta), L x A = medida do produto que ela abraca (vao = L x A + folga).
Uso: python E0013_luva_cinta.py C L A [t] [--var recorte=nao|meia_lua] [--var visor=nao|retangular|redondo]"""
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, rect, rrect, circle, cli
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0013', 'luva_cinta'
SIZES = [(50, 60, 25), (80, 100, 40), (150, 160, 60)]


def build(C, L, A, t=0.4, recorte='nao', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 20 and L >= 25 and A >= 8, 'minimos: C 20, L 25, A 8 mm'
    folga = 1.0
    st = Structure(CODE, SLUG, 'Luva / cinta para caixa ou produto', 'Sleeve / belly band', 'Gaveta', 'luva (tubo aberto colado)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 250 a 350 g', {'recorte': recorte, 'visor': visor},
                   ['Vincar as 4 linhas azuis.', 'Passar cola no lado impresso da aba de cola.',
                    'Fechar o tubo: a aba gruda por dentro do painel Lado (emenda).', 'Vestir a caixa/produto (vao = L x A + 1 mm).'])
    pc = Piece('luva', 'Luva', 'Sleeve')
    Ws = R(L + folga + t); Hs = R(A + folga + t); Len = R(C)
    G = R(max(6, min(15, Hs - t - 2)))
    x = [0, Ws, Ws + Hs, 2 * Ws + Hs, 2 * Ws + 2 * Hs - t]
    top = rect(0, 0, Ws, Len); cover = None
    if visor != 'nao':
        m = max(6.0, 0.12 * min(Ws, Len))
        fl = R(max(20.0, 0.3 * Len))                    # (rodada 3, banca de arte) faixa reservada para a logo embaixo do visor
        y0w, y1w = m + fl, Len - m
        assert y1w - y0w >= 12, 'cinta curta demais para visor + faixa da logo (aumente C ou use visor=nao)'
        win = circle(Ws / 2, (y0w + y1w) / 2, min(Ws - 2 * m, y1w - y0w) / 2) if visor == 'redondo' else rrect(m, y0w, Ws - m, y1w, 3.0)
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': win, 'motivo': 'visor (abertura)', 'tipo': 'proibido'})
    pc.add('TP', 'Frente (topo)', 'Front (top)', 'face', top)
    pc.add('S1', 'Lado', 'Side', 'face', rect(x[1], 0, x[2], Len), 'TP', [(x[1], 0), (x[1], Len)], 90)
    bs = rect(x[2], 0, x[3], Len)
    if recorte != 'nao':     # meia-lua nas 2 bordas do Verso: puxar a luva / ver o produto
        r = R(min(12, 0.2 * Ws, 0.35 * Len))
        cover = bs
        bs = recorte_meia_lua(recorte_meia_lua(bs, (x[2] + x[3]) / 2, 0, r, 2.0), (x[2] + x[3]) / 2, Len, r, 2.0)
    pc.add('BS', 'Verso (baixo)', 'Back (bottom)', 'face', bs, 'S1', [(x[2], 0), (x[2], Len)], 90, cover=cover)
    pc.add('S2', 'Lado (emenda)', 'Side (seam)', 'face', rect(x[3], 0, x[4], Len), 'BS', [(x[3], 0), (x[3], Len)], 90)
    ch = R(min(4, G * 0.3, Len * 0.1))
    gp = [(0, 1.0), (-G, 1.0 + ch), (-G, Len - 1.0 - ch), (0, Len - 1.0)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'TP', [(0, 1.0), (0, Len - 1.0)], 90)
    gc = cola_recuada(gp, [(0, 1.0), (0, Len - 1.0)])
    pc.glue.append({'panel': 'COLA', 'target': 'S2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro do Lado (emenda)'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Ws, 0, Len, -Hs, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    pc.art += [{'panel': 'TP', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente da luva; texto lido com a cinta na vertical (C para cima). Gire no site se a cinta for horizontal.'},
               {'panel': 'S1', 'up3d': (0, 1, 0)}, {'panel': 'BS', 'up3d': (0, 1, 0)}, {'panel': 'S2', 'up3d': (0, 1, 0)}]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Ws), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Ws), (x[3], x[4], '%g' % (Hs - t))]
    pc.cotas_v = [(0, Len, '%g' % Len)]
    pc.checks += [('vao na largura = L + folga (+t da aba de cola)', Ws - t, L + folga, 0.01),
                  ('vao na altura = A + folga', Hs - t, A + folga, 0.01),
                  ('planificado = G + 2Ws + 2Hs - t', x[4] + G, G + 2 * Ws + 2 * Hs - t, 0.01)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
