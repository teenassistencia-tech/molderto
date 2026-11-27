# -*- coding: utf-8 -*-
"""E0022 - Berco (calco) com furos para doces: plataforma furada sobre 4 pernas dobradas (sem cola). Cartao.
Vai dentro de uma caixa (E0012, E0021, E0007...) e segura brigadeiros/bombons/cupcakes em forminha, frascos, velas etc.
C x L = medida INTERNA da caixa onde o berco entra; A = altura do berco (profundidade do alveolo).
Uso: python E0022_berco_doces.py C L A [t] [--var grade=auto|3x2|4x3...] [--var furo=redondo|quadrado] [--var d=auto|35]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli

CODE, SLUG = 'E0022', 'berco_doces'
SIZES = [(80, 80, 20), (120, 120, 20), (200, 150, 25)]
PASSO_PADRAO = 36.0     # passo minimo da grade auto: furo ~30-33 mm (brigadeiro na forminha n. 4)


def grade_auto(W, H, passo=PASSO_PADRAO):
    return max(1, int(W // passo)), max(1, int(H // passo))


def build(C, L, A, t=0.4, grade='auto', furo='redondo', d='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 40 and A >= 10, 'minimos: C 40, L 40, A 10 mm'
    Wx = R(C - 1.0 - t); Wy = R(L - 1.0 - t)     # folga total 1 mm + espessura das pernas: entra solto na caixa
    Hl = R(A - t / 2)                            # perna: plataforma fica a A do fundo da caixa
    web = 8.0 if furo == 'quadrado' else 6.0      # (rodada 5, corte) quadrado: ponte 8 mm e borda 7 mm (tira reta longa ondula)
    off = 3.0 if furo == 'quadrado' else 2.0
    nx, ny = grade_auto(Wx - 4.0 - (2.0 if furo == 'quadrado' else 0.0), Wy - 4.0 - (2.0 if furo == 'quadrado' else 0.0), PASSO_PADRAO) if grade == 'auto' else map(int, grade.lower().split('x'))
    cw, ch = (Wx - 2 * off) / nx, (Wy - 2 * off) / ny     # borda: off + meia ponte (5 mm redondo, 7 mm quadrado)
    if d == 'auto':     # (rodada 5, volta 2) furo auto limitado a 33 mm (redondo) / 31 mm (lado do quadrado): a forminha n. 4 nao cai
        dd = R(min(min(cw, ch) - web, 33.0 if furo == 'redondo' else 31.0))
        if furo == 'quadrado' and dd < 28.0 and min(cw, ch) - 7.0 >= 28.0: web = 7.0; dd = R(min(min(cw, ch) - web, 31.0))
    else:
        dd = R(float(d))
    assert dd >= 15, 'furo menor que 15 mm: diminua a grade'
    assert dd <= min(cw, ch) - web + 1e-6, 'furo grande demais para a grade (ponte < 6 mm)'
    st = Structure(CODE, SLUG, 'Berço com furos para doces (calço sem cola)', 'Treat insert with holes (glueless riser)', 'Alimentos',
                   'berço / calço (insert) de plataforma furada',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (alimento: cartao proprio para contato ou forminhas)',
                   {'grade': '%dx%d' % (nx, ny), 'furo': furo, 'd': '%.1f' % dd},
                   ['Vincar as 4 linhas azuis.', 'Dobrar as 4 pernas para baixo (lado sem impressao para dentro).',
                    'Colocar o berco dentro da caixa: as pernas encostam nas paredes e seguram em pe, sem cola.',
                    'Colocar um doce (na forminha) em cada furo.',
                    'Caixa com lingueta (E0021): altura do berco <= altura da caixa - lingueta - 3 mm. Arte do berco: so cor/padrao sem direcao; tinta e verniz proprios para embalagem de alimento.'])
    pc = Piece('berco', 'Berco', 'Insert')
    pc.add('P', 'Plataforma', 'Platform', 'face', rect(0, 0, Wx, Wy))
    pc.add('PF', 'Perna frente', 'Front leg', 'leg', rect(0, -Hl, Wx, 0), 'P', [(1.0, 0), (R(Wx - 1.0), 0)], 90)
    pc.add('PV', 'Perna tras', 'Back leg', 'leg', rect(0, Wy, Wx, Wy + Hl), 'P', [(1.0, Wy), (R(Wx - 1.0), Wy)], 90)
    # pernas laterais recuam 1t + 0,5 em cada ponta: nao batem nas pernas da frente/tras
    rc = R(t + 0.5)
    pc.add('PE', 'Perna esquerda', 'Left leg', 'leg', rect(-Hl, rc, 0, Wy - rc), 'P', [(0, R(rc + 1.0)), (0, R(Wy - rc - 1.0))], 90)
    pc.add('PD', 'Perna direita', 'Right leg', 'leg', rect(Wx, rc, Wx + Hl, Wy - rc), 'P', [(Wx, R(rc + 1.0)), (Wx, R(Wy - rc - 1.0))], 90)   # (rodada 5, vinco/corte) vincos param 1 mm antes das pontas (alivio, nao inicia rasgo)
    # cantos livres das pernas com raio 2 (sem ponta que rasga)
    for k in ('PF', 'PV', 'PE', 'PD'):
        p = pc.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        if k == 'PF': idx = {0: 2.0, 1: 2.0}; pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        elif k == 'PV': idx = {2: 2.0, 3: 2.0}; pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        elif k == 'PE': idx = {0: 2.0, 3: 2.0}; pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        else: idx = {1: 2.0, 2: 2.0}; pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        p.cover = p.pts if k in ('PF', 'PV') else (rect(-Hl, 0, 0, Wy) if k == 'PE' else rect(Wx, 0, Wx + Hl, Wy))   # recuo de canto (t + 0,5) e intencional
        p.pts = fillet(pts, idx)
        pc.no_art.append({'poly': p.pts, 'motivo': 'perna (fica escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    holes = []
    for i in range(nx):
        for j in range(ny):
            cx = R(off + cw * (i + 0.5)); cy = R(off + ch * (j + 0.5))
            hp = circle(cx, cy, dd / 2) if furo == 'redondo' else rrect(cx - dd / 2, cy - dd / 2, cx + dd / 2, cy + dd / 2, 3.0)
            pc.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo'})
            pc.no_art.append({'poly': hp, 'motivo': 'furo do doce', 'tipo': 'proibido'})
            holes.append(hp)
    # (rodada 5, arte) pontes de 5-8 mm nao comportam logo: plataforma so aceita cor/padrao sem direcao (o berco entra girado)
    pc.so_cor.append('P')
    pc.box = {'bbox': (0, Wx, 0, Wy, -Hl, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    from shapely.geometry import Polygon as _P
    pmin = min(_P(rect(0, 0, Wx, Wy)).exterior.distance(_P(h)) for h in holes)
    if d == 'auto': pc.checks.append(('furo automatico entre 28 e 34 mm (forminha n. 4)', min(max(dd, 28.0), 34.0), dd, 0.01))
    pc.checks += [('plataforma = C - 1 - t (entra solta na caixa)', Wx, C - 1 - t, 0.01),
                  ('plataforma = L - 1 - t', Wy, L - 1 - t, 0.01),
                  ('perna = A - t/2', Hl, A - t / 2, 0.01),
                  ('ponte furo-vinco >= 5 mm (7 no quadrado)', min(pmin, off + web / 2), off + web / 2, 0.01),
                  ('furo >= 15 mm', min(dd, 15), 15, 0.01)]
    pc.cotas_h = [(-Hl, 0, '%g' % Hl), (0, Wx, '%g' % Wx), (Wx, Wx + Hl, '%g' % Hl)]
    pc.cotas_v = [(-Hl, 0, '%g' % Hl), (0, Wy, '%g' % Wy), (Wy, Wy + Hl, '%g' % Hl)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
