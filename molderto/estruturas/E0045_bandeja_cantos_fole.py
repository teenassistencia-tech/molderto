# -*- coding: utf-8 -*-
"""E0045 - Bandeja estanque de cantos em fole (gusset corner tray). Cartao.
Uma peca sem nenhum corte nos cantos: cada canto e um quadrado com vinco diagonal que vira uma "orelha" dupla;
a orelha deita por FORA da parede lateral e cola ali (1 ponto de cola por canto). Como o canto nao e cortado,
a bandeja nao vaza: doces melados, bolo de pote, salgados com molho, frutas, petiscos, tortinhas.
C x L x A = medida interna (as orelhas ficam por fora e nao roubam espaco). As orelhas deitam nas paredes de comprimento L.
Uso: python E0045_bandeja_cantos_fole.py C L A [t] [--var recorte=nao|dedo]"""
import math
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import recorte_meia_lua
from shapely.geometry import Polygon as _Pg

CODE, SLUG = 'E0045', 'bandeja_cantos_fole'
SIZES = [(100, 80, 25), (160, 120, 35), (240, 160, 45)]


def build(C, L, A, t=0.4, recorte='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert recorte in ('nao', 'dedo')
    Bx = R(C + t); By = R(L + t); Hw = R(A + t / 2)
    assert 50 <= C <= 300 and 40 <= L <= 250 and 12 <= A <= 80, 'C 50 a 300, L 40 a 250, A 12 a 80 mm'
    assert By >= 2 * Hw + 6, 'L pequeno para a altura: as 2 orelhas da mesma parede se encontram (use L >= 2A + 6)'
    st = Structure(CODE, SLUG, 'Bandeja estanque de cantos em fole', 'Leak-proof gusset corner tray', 'Bandejas',
                   'bandeja de cantos em fole (gusset corners, sem corte no canto)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao de fibra virgem (SBS/GC1) 250 a 300 g; alimento umido: com barreira PE/PLA propria para dobra (evitar triplex reciclado 350 g: racha no canto)', {'recorte': recorte},
                   ['Vincar todas as linhas azuis, inclusive as 4 diagonais dos cantos (pre-dobrar cada diagonal 180 graus com o lado impresso para fora e abrir de novo).',
                    'Levantar as 4 paredes. Em cada canto o quadrado dobra pela diagonal e forma uma orelha dupla apontando para fora.',
                    'Deitar cada orelha por FORA da parede lateral (comprimento L), na direcao do meio da parede: a camada de baixo da orelha encosta na parede.',
                    'Antes de deitar: hot-melt no verso da camada de fora (tracejado verde) e fechar a orelha sobre si mesma (vira um bloco).',
                    'Hot-melt no lado impresso da camada de baixo (verde) e deitar a orelha por fora da parede lateral; apertar 10 s. As paredes ficam travadas a 90 graus.',
                    'Canto sem corte = nao vaza. Para molho/calda use cartao com barreira ou forro de papel manteiga.'])
    pc = Piece('bandeja', 'Bandeja', 'Tray')
    # vista por baixo (lado de fora do fundo): esquerda/direita da bandeja montada ficam trocadas na faca
    pc.add('B', 'Fundo (por baixo)', 'Base (underside)', 'face', rect(0, 0, Bx, By))
    pc.add('PF', 'Parede frente', 'Front wall', 'face', rect(0, -Hw, Bx, 0), 'B', [(0, 0), (Bx, 0)], 90)
    pc.add('PV', 'Parede verso', 'Back wall', 'face', rect(0, By, Bx, By + Hw), 'B', [(0, By), (Bx, By)], 90)
    pc.add('PE', 'Parede direita', 'Right wall', 'face', rect(-Hw, 0, 0, By), 'B', [(0, 0), (0, By)], 90)
    pc.add('PD', 'Parede esquerda', 'Left wall', 'face', rect(Bx, 0, Bx + Hw, By), 'B', [(Bx, 0), (Bx, By)], 90)
    rec = 2.5                                            # cola recuada dos 2 vincos da orelha e da borda livre
    for wall, ys, yb in (('PF', -1, 0.0), ('PV', 1, By)):
        for side, xs, xb in (('PE', -1, 0.0), ('PD', 1, Bx)):
            P = lambda u, v: (R(xb + xs * u), R(yb + ys * v))        # u para fora em x, v para fora em y
            O, Pa, Pd, Pb = P(0, 0), P(0, Hw), P(Hw, Hw), P(Hw, 0)
            sfx = wall[1] + ('E' if side == 'PE' else 'D')
            pc.add('OA' + sfx, 'Orelha (camada de fora)', 'Gusset (outer layer)', 'flap', [O, Pa, Pd], wall, [O, Pa], 90)
            pc.add('OB' + sfx, 'Orelha (camada de baixo)', 'Gusset (inner layer)', 'flap', [O, Pd, Pb], 'OA' + sfx, [O, Pd], 180)
            pc.panels['OB' + sfx].vinco_recuo = (2.0, 1.0)   # (banca vinco/corte) diagonal desenhada para 2 mm antes do vertice de 5 vincos e 1 mm antes do canto (sem corte: canto continua estanque)
            pc.vincos_extra.append({'id': 'V' + sfx, 'pts': [O, Pb], 'nota': 'vinco entre a orelha e a parede lateral (fecha o canto)'})
            # area de cola: triangulo da camada de baixo recuado
            tri = _Pg([O, Pd, Pb]).buffer(-rec, join_style=2)
            g = [(R(a), R(b)) for a, b in tri.exterior.coords[:-1]]
            # onde ela pousa na parede lateral: espelho pelo vinco O-Pb (y = yb)
            gr = [(a, R(2 * yb - b)) for a, b in g]
            pc.glue.append({'panel': 'OB' + sfx, 'target': side, 'poly': g, 'lado': 'frente',
                            'nota': 'cola (hot-melt) no lado impresso da camada de baixo da orelha; gruda por FORA da parede lateral (sem verniz no ponto de cola)'})
            # (banca vinco) 2a cola: camada de fora sobre a camada de baixo (verso com verso) -> canto vira bloco rigido, paredes travam a 90 graus
            triA = _Pg([O, Pa, Pd]).buffer(-rec, join_style=2)
            gA = [(R(a), R(b)) for a, b in triA.exterior.coords[:-1]]
            pc.glue.append({'panel': 'OA' + sfx, 'target': 'OB' + sfx, 'poly': gA, 'lado': 'verso',
                            'nota': 'cola (hot-melt) no VERSO da camada de fora; gruda no verso da camada de baixo (a orelha vira um bloco so)'})
            pc.no_art.append({'poly': g, 'motivo': 'cola', 'tipo': 'proibido'})
            # (banca arte) camada de fora: so cor = fundo da parede lateral onde ela deita; sangria 3 mm alem do corte e 2 mm sobre a diagonal
            d2 = R(2.0 * 2 ** 0.5)
            sang = [P(0, 0), P(0, Hw + 3.0), P(Hw + 3.0 + d2, Hw + 3.0), P(d2, 0)]
            pc.so_cor_info = getattr(pc, 'so_cor_info', {})
            pc.so_cor_info['OA' + sfx] = {'cor_de': side, 'poligono_sangria': sang,
                                          'regra_cor': 'usar o fundo da %s (a orelha deita por fora dela); degrade/padrao nao casa na orelha' % pc.panels[side].pt}
            pc.no_art.append({'poly': gr, 'motivo': 'recebe cola (sem verniz/laminacao)', 'tipo': 'proibido'})
            pc.no_art.append({'poly': [(a, R(2 * yb - b)) for a, b in [O, Pd, Pb]], 'motivo': 'coberto pela orelha (aceita o fundo da parede, sem texto)', 'tipo': 'evitar_texto'})
    if recorte == 'dedo':
        r = R(min(15.0, 0.12 * Bx + 5, 0.45 * Hw))
        for wid, yfree in (('PF', -Hw), ('PV', By + Hw)):
            p = pc.panels[wid]
            p.cover = p.pts
            p.pts = recorte_meia_lua(p.pts, Bx / 2, yfree, r, 2.0)
            pc.no_art.append({'poly': [(R(Bx / 2 + (r + 0.5) * math.cos(k * math.pi / 20)), R(yfree + (r + 0.5) * math.sin(k * math.pi / 20))) for k in range(40)],
                              'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.checks.append(('recorte de dedo nao passa da metade da parede', min(r, 0.5 * Hw), r, 0.01))
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de BAIXO (externa); o interior e o verso do cartao'})
    pc.art.append({'panel': 'PF', 'up3d': (0, 0, -1), 'principal': True, 'nota': 'parede da frente (face principal da logo)'})
    for w in ('PV', 'PE', 'PD'):
        pc.art.append({'panel': w, 'up3d': (0, 0, -1), 'nota': 'parede lateral: as orelhas cobrem os 2 cantos de cima (logo no meio)' if w in ('PE', 'PD') else ''})
    pc.so_cor += [k for k in pc.panels if k.startswith('OA')]   # (banca arte) cor da orelha = fundo da parede lateral onde ela deita (o site copia)
    if recorte == 'dedo':   # (banca arte) area de logo da frente: faixa abaixo do recorte de dedo
        pc.art[1]['area_logo'] = [(8.0, R(-Hw + r + 5.0)), (R(Bx - 8.0), R(-Hw + r + 5.0)), (R(Bx - 8.0), -3.0), (8.0, -3.0)]
    pc.checks += [('base vinco a vinco = C + t', Bx, C + t, 0.01), ('base vinco a vinco = L + t', By, L + t, 0.01),
                  ('parede = A + t/2', Hw, A + t / 2, 0.01),
                  ('orelhas da mesma parede nao se encontram (L + t >= 2 x parede + 6)', min(By, 2 * Hw + 6), 2 * Hw + 6, 0.01),
                  ('planificado = (C + t + 2 parede) x (L + t + 2 parede)', (pc.bounds()[2] - pc.bounds()[0]) * (pc.bounds()[3] - pc.bounds()[1]), (Bx + 2 * Hw) * (By + 2 * Hw), 0.1)]
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    pc.swap_ids('PE', 'PD')   # (28/11, revisao geral) peca vista por baixo: id passa a bater com o nome (PE = Parede esquerda da caixa montada)
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
