# -*- coding: utf-8 -*-
"""E0083 - Cabecalho para saquinho (header card / bag topper). Cartao.
Cartao dobrado que abraca a boca do saquinho plastico (ou de papel) e e grampeado/colado em baixo; furo de pendurar
(euro ou redondo) atravessando as 2 folhas. Uso: biscoito, bala, bijuteria, meia, sementes, acessorio de celular.
C = largura (igual a boca do saquinho), A = altura de cada folha (parte visivel), L = fole do topo (0 = dobra simples;
>0 = topo reto de L mm para saquinho grosso / produto volumoso).
Uso: python E0083_cabecalho_saquinho.py C L A [t] [--var furo=euro|redondo|nao] [--var cantos=arredondados|retos]"""
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0083', 'cabecalho_saquinho'
SIZES = [(80, 0, 40), (120, 0, 45), (160, 15, 55)]


def furo_shape(cx, cy, tipo, W):
    if tipo == 'redondo':
        g = Point(cx, cy).buffer(3.0, 24)      # O 6 mm
    else:   # euro (sombrero): fenda 30 x 6 com bossa central O 12 para cima (mesmo desenho da E0014)
        w = 30.0 if W >= 100 else 25.0          # (banca arte) C < 100: fenda de 25 mm (sobra lugar para a logo ao lado)
        g = unary_union([sbox(cx - w / 2 + 3, cy - 3, cx + w / 2 - 3, cy + 3), Point(cx - w / 2 + 3, cy).buffer(3, 16),
                         Point(cx + w / 2 - 3, cy).buffer(3, 16), Point(cx, cy + 3).buffer(6, 24)]).buffer(1.0).buffer(-1.0)   # (banca corte) R1 na juncao fenda/bossa
    g = g.simplify(0.02)                      # (banca corte) sem micro-segmentos (plotter)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=0.4, furo='euro', cantos='arredondados'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('euro', 'redondo', 'nao') and cantos in ('arredondados', 'retos')
    assert C >= 50 and A >= 25, 'minimos: C 50, A 25 mm'
    assert 0 <= L <= 40, 'fole do topo L de 0 a 40 mm'
    if furo == 'euro': assert A >= 36 and C >= 55, 'furo euro pede A >= 36 mm (ponte 7 + furo 12 + faixa de grampo 12 + 5) e C >= 55 (espaco para a logo ao lado do furo)'
    if furo == 'redondo': assert A >= 30, 'furo redondo pede A >= 30 mm (ponte 7 + furo 6 + faixa de grampo 12 + 5)'
    st = Structure(CODE, SLUG, 'Cabeçalho para saquinho (header card)', 'Bag topper (header card)', 'Sacolas',
                   'header card / bag topper (cartao dobrado com furo de pendurar)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao 250 a 350 g (supremo, kraft ou couche fosco); acima de 350 g so com fole L >= 3',
                   {'furo': furo, 'cantos': cantos},
                   ['Cortar (fibra do cartao paralela a dobra do topo).',
                    ('Vincar a linha azul e dobrar ao meio: a Frente e o Verso ficam por fora.' if t < 0.35 else
                     'Vincar as 2 linhas azuis (vinco duplo, %g mm entre elas: cartao grosso nao racha) e dobrar ao meio: a Frente e o Verso ficam por fora.' % R(2 * t)) if L == 0 else
                    'Vincar as 2 linhas azuis: o Topo fica reto (largura L) e Frente e Verso descem paralelas.',
                    'Encaixar a boca do saquinho (ja fechado/selado) ate encostar na dobra. Saquinho com ziper ou solda grossa: usar fole L >= 3.',
                    'Prender embaixo com 2 grampos na faixa de grampo (12 mm de baixo) ou fita dupla face entre o cartao e o saquinho.',
                    'Conferir que os 2 furos coincidem antes de grampear; pendurar no gancho.'])
    pc = Piece('cabecalho', 'Cabecalho', 'Header card')
    rc = 3.0 if cantos == 'arredondados' else 0.0       # canto livre convexo: R3 arredondado; retos = R0 (banca corte: canto convexo nao rasga, permite corte comum)
    rc = min(rc, A / 4)
    duplo = L > 0 or t >= 0.35                           # (banca vinco) dobra de 180 graus em cartao >= 0,35 mm: vinco duplo 2t
    Lt = R(L + t) if L > 0 else (R(2 * t) if duplo else 0.0)   # topo reto entre os 2 vincos (fole interno L)
    yT = A + Lt                                          # inicio do Verso
    # Frente: cantos de baixo arredondados, lado de cima reto (vinco)
    fl = (lambda pts, d: fillet(pts, d)) if rc > 0 else (lambda pts, d: pts)
    F = fl(rect(0, 0, C, A), {0: rc, 1: rc})
    pc.add('F', 'Frente', 'Front', 'face', F, cover=rect(0, 0, C, A))
    if duplo:
        pc.add('T', 'Topo' if L > 0 else 'Lombada (vinco duplo)', 'Top' if L > 0 else 'Spine (double score)', 'topo', rect(0, A, C, yT), 'F', [(0, A), (C, A)], 90)
        V = fl(rect(0, yT, C, yT + A), {2: rc, 3: rc})
        pc.add('V', 'Verso (atras)', 'Back', 'verso', V, 'T', [(0, yT), (C, yT)], 90, cover=rect(0, yT, C, yT + A))
    else:
        V = fl(rect(0, A, C, 2 * A), {2: rc, 3: rc})
        pc.add('V', 'Verso (atras)', 'Back', 'verso', V, 'F', [(0, A), (C, A)], 180, cover=rect(0, A, C, 2 * A))
    ymid = A + Lt / 2                                    # eixo de espelho: furos coincidem depois de dobrar
    dfuro_top = 0.0
    if furo != 'nao':
        hgt = 12.0 if furo == 'euro' else 6.0            # altura do furo (euro: fenda 6 + bossa ate +9 do centro)
        # centro do furo: ponte >= 7 mm entre o furo e a dobra (aguenta o peso), e acima da metade da folha
        top_ext = 9.0 if furo == 'euro' else 3.0     # quanto o furo sobe acima do centro
        yc = R(max(17.0 + 3.0, min(A - 7.0 - top_ext, A - 10.0 - top_ext)))   # ponte 10 mm (minimo 7) e furo acima da faixa de grampo + 5
        h1 = furo_shape(C / 2, yc, furo, C)
        h2 = [(x, R(2 * ymid - y)) for x, y in h1]
        for h, nm in ((h1, 'furo de pendurar (frente)'), (h2, 'furo de pendurar (verso)')):
            pc.extra_cuts.append({'pts': h, 'closed': True, 'nome': nm})
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in Polygon(h).buffer(2.5).exterior.coords[:-1]],
                              'motivo': 'furo de pendurar (+2,5 mm): sem logo/texto', 'tipo': 'proibido'})
        dfuro_top = A - max(y for x, y in h1)
        pc.checks.append(('ponte entre o furo e a dobra >= 7 mm (normal 10)', dfuro_top, max(7.0, dfuro_top), 0.01))   # (banca corte) grava o valor real
        pc.checks.append(('furo das 2 folhas coincide (espelho no eixo da dobra)',
                          Polygon(h1).symmetric_difference(Polygon([(x, R(2 * ymid - y)) for x, y in h2])).area, 0.0, 0.05))
        yb = min(y for x, y in h1)
        pc.checks.append(('folga entre o furo e a faixa de grampo (12 mm) >= 5', yb - 12.0, max(5.0, yb - 12.0), 0.01))
    # faixa de grampo/fita: 12 mm de baixo nas 2 folhas -> evitar texto (grampo atravessa)
    for (y0, y1) in ((0, 12.0), (yT + A - 12.0, yT + A)):
        pc.no_art.append({'poly': rect(0, y0, C, y1), 'motivo': 'faixa de grampo / fita dupla face (12 mm): sem texto pequeno, cor e fundo podem passar', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente: logo e nome do produto acima/aos lados do furo; dobra em cima'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'verso: ingredientes, validade, contato; codigo de barras ao lado do furo so a partir de C 100 (no P com furo euro o EAN nao cabe: usar furo redondo ou tamanho maior); de pe com a frente'})
    if Lt >= 12:
        pc.art.append({'panel': 'T', 'up3d': (0, 0, -1), 'nota': 'topo reto: nome curto ou so cor (visivel de cima na gondola)'})
    elif duplo:   # topo estreito (< 12 mm): sem area segura para texto -> so cor, continuando a cor da Frente
        pc.so_cor = ['T']
        pc.so_cor_info = {'T': {'cor_de': 'F', 'nota': 'topo/lombada estreita (%g mm): so cor / fundo continuo da Frente, sem texto' % Lt}}
    # montagem 3D (o fold3d dobra para longe de quem olha a Frente)
    if duplo:
        pc.box = {'bbox': (0, C, 0, A, -Lt, 0), 'faces': ['z0', 'z1', 'y1']}
    else:
        pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    hF = pc.panels['F'].poly.bounds; hV = pc.panels['V'].poly.bounds   # (banca vinco) mede os poligonos reais
    pc.checks.append(('altura real da Frente = A', hF[3] - hF[1], A, 0.01))
    pc.checks.append(('altura real do Verso = A', hV[3] - hV[1], A, 0.01))
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = [(0, A, '%g' % A)] + ([(A, yT, '%g' % Lt)] if L > 0 else []) + [(yT, yT + A, '%g' % A)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
