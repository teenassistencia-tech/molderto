# -*- coding: utf-8 -*-
"""E0083 - Cabecalho para saquinho (header card / bag topper). Cartao.
Cartao dobrado que abraca a boca do saquinho plastico (ou de papel) e e grampeado/colado em baixo; furo de pendurar
(euro ou redondo) atravessando as 2 folhas. Uso: biscoito, bala, bijuteria, meia, sementes, acessorio de celular.
C = largura (igual a boca do saquinho), A = altura de cada folha (parte visivel), L = fole do topo (0 = dobra simples;
>0 = topo reto de L mm para saquinho grosso / produto volumoso).
Uso: python E0083_cabecalho_saquinho.py C L A [t] [--var furo=euro|redondo|nao] [--var cantos=arredondados|retos]
     [--var verso=igual|curto]  (curto: verso so ate abaixo do furo + faixa de grampo; economiza cartao)"""
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
import math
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


def build(C, L, A, t=0.4, furo='euro', cantos='arredondados', verso='igual'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('euro', 'redondo', 'nao') and cantos in ('arredondados', 'retos') and verso in ('igual', 'curto')
    assert C >= 50 and A >= 25, 'minimos: C 50, A 25 mm'
    assert 0 <= L <= 40, 'fole do topo L de 0 a 40 mm'
    if furo == 'euro': assert A >= 36 and C >= 55, 'furo euro pede A >= 36 mm (ponte 7 + furo 12 + faixa de grampo 12 + 5) e C >= 55 (espaco para a logo ao lado do furo)'
    if furo == 'redondo': assert A >= 30, 'furo redondo pede A >= 30 mm (ponte 7 + furo 6 + faixa de grampo 12 + 5)'
    # (29/11 19h17, investigador) verso=curto: o Verso desce so ate cobrir o furo + 5 mm + faixa de grampo 12 mm
    if furo == 'euro': yb_furo = R(max(20.0, min(A - 16.0, A - 19.0))) - 3.0 - 1.0   # base da fenda (centro - 3) com o R1
    elif furo == 'redondo': yb_furo = R(max(20.0, min(A - 10.0, A - 13.0))) - 3.0
    else: yb_furo = A
    if verso == 'curto':
        Av = R(max((A - yb_furo) + 5.0 + 12.0, 25.0, math.ceil(0.5 * A)))
        assert Av <= A - 8.0, 'verso curto pede A maior (o verso ficaria com %g de %g mm): use verso=igual' % (Av, A)
    else:
        Av = A
    st = Structure(CODE, SLUG, 'Cabeçalho para saquinho (header card)', 'Bag topper (header card)', 'Sacolas',
                   'header card / bag topper (cartao dobrado com furo de pendurar)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao 250 a 350 g (supremo, kraft ou couche fosco); acima de 350 g so com fole L >= 3',
                   {'furo': furo, 'cantos': cantos, 'verso': verso},
                   ['Cortar (fibra do cartao paralela a dobra do topo).',
                    ('Vincar a linha azul e dobrar ao meio: a Frente e o Verso ficam por fora.' if t < 0.35 else
                     'Vincar a linha azul (vinco simples com canal largo; cartao 300-350 g: pre-dobrar com a regua) e dobrar ao meio: a Frente e o Verso ficam por fora.') if L == 0 else
                    'Vincar as 2 linhas azuis: o Topo fica reto (largura L) e Frente e Verso descem paralelas.',
                    'Encaixar a boca do saquinho (ja fechado/selado) ate encostar na dobra. Saquinho com ziper ou solda grossa: usar fole L >= 3.',
                    ('Prender embaixo com 2 grampos na faixa de grampo (12 mm de baixo) ou fita dupla face entre o cartao e o saquinho.' if verso == 'igual' else
                     'Prender com 2 grampos na faixa de grampo = os 12 mm de baixo do Verso curto (o grampo atravessa Frente, saquinho e Verso nessa altura).'),
                    ('Conferir que os 2 furos coincidem antes de grampear; pendurar no gancho.' if furo != 'nao' else 'Sem furo: o saquinho fica deitado ou em pe na prateleira (nao pendura).')])
    pc = Piece('cabecalho', 'Cabecalho', 'Header card')
    rc = 3.0 if cantos == 'arredondados' else 0.0       # canto livre convexo: R3 arredondado; retos = R0 (banca corte: canto convexo nao rasga, permite corte comum)
    rc = min(rc, A / 4)
    duplo = L > 0                # (revisao geral 30/11, banca vinco/corte) L = 0: vinco SIMPLES de 180 graus (2 vincos a 2t = 0,8 mm nao se faz em faca de aco)
    Lt = R(L + t) if L > 0 else (R(2 * t) if duplo else 0.0)   # topo reto entre os 2 vincos (fole interno L)
    yT = A + Lt                                          # inicio do Verso
    # Frente: cantos de baixo arredondados, lado de cima reto (vinco)
    fl = (lambda pts, d: fillet(pts, d)) if rc > 0 else (lambda pts, d: pts)
    F = fl(rect(0, 0, C, A), {0: rc, 1: rc})
    pc.add('F', 'Frente', 'Front', 'face', F, cover=rect(0, 0, C, A))
    if duplo:
        pc.add('T', 'Topo' if L > 0 else 'Lombada (vinco duplo)', 'Top' if L > 0 else 'Spine (double score)', 'topo', rect(0, A, C, yT), 'F', [(0, A), (C, A)], 90)
        V = fl(rect(0, yT, C, yT + Av), {2: rc, 3: rc})
        pc.add('V', 'Verso (atras)', 'Back', 'verso', V, 'T', [(0, yT), (C, yT)], 90, cover=rect(0, yT, C, yT + Av))
    else:
        V = fl(rect(0, A, C, A + Av), {2: rc, 3: rc})
        pc.add('V', 'Verso (atras)', 'Back', 'verso', V, 'F', [(0, A), (C, A)], 180, cover=rect(0, A, C, A + Av))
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
        yg = 12.0 if verso == 'igual' else (A - Av) + 12.0   # topo da faixa de grampo na Frente
        pc.checks.append(('folga entre o furo e a faixa de grampo (12 mm) >= 5', yb - yg, max(5.0, yb - yg), 0.01))
        if verso == 'curto':
            pc.checks.append(('verso curto cobre o furo inteiro (furo do verso dentro do Verso)', Polygon(h2).difference(pc.panels['V'].poly.buffer(-1.0)).area, 0.0, 0.01))
    # faixa de grampo/fita: 12 mm de baixo nas 2 folhas -> evitar texto (grampo atravessa)
    for (y0, y1) in (((0, 12.0), (yT + A - 12.0, yT + A)) if verso == 'igual' else ((A - Av, A - Av + 12.0), (yT + Av - 12.0, yT + Av))):
        pc.no_art.append({'poly': rect(0, y0, C, y1), 'motivo': 'faixa de grampo / fita dupla face (12 mm): sem texto pequeno, cor e fundo podem passar', 'tipo': 'evitar_texto'})
    artF = {'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente: logo e nome do produto acima/aos lados do furo; dobra em cima'}
    if verso == 'curto':   # (banca arte 29/11 19h17) a faixa de grampo corta a Frente em 2: as 2 partes ficam na area segura (ilhas) e a logo vai SEMPRE na parte de cima
        artF['ilhas_seguras'] = True
        artF['nota'] += ('; verso curto: grampos a %g-%g mm da base da Frente; a Frente fica solta (sem grampo) nos %g mm de baixo: cor/ilustracao ok, texto pequeno ok' % (A - Av, A - Av + 12, A - Av))
        sup = sbox(3.0, A - Av + 12.0 + 3.0, C - 3.0, A - 3.0)
        for c in pc.extra_cuts:
            if c['nome'].endswith('(frente)'): sup = sup.difference(Polygon(c['pts']).buffer(2.5 + 3.0))
        from molderto import _area_logo_auto
        # (site 29/11 obs. MD-2058) sem furo, a parte de cima fica baixa (~7 mm): a logo vai na parte MAIOR (a de baixo, solta, tambem fica a vista na frente do saquinho)
        inf = sbox(3.0, 3.0, C - 3.0, A - Av - 3.0) if A - Av - 6.0 > 0 else None
        if furo == 'nao' and inf is not None and (A - Av - 6.0) > (sup.bounds[3] - sup.bounds[1] if not sup.is_empty else 0):
            sup = inf
            artF['nota'] = ('frente sem furo: logo e nome na parte de BAIXO (solta, a vista, %g mm uteis); faixa de cima de %g mm so para slogan/texto curto; faixa de grampo (%g-%g mm da base) sem texto; dobra em cima'
                            % (R(A - Av - 6.0), R(Av - 12.0 - 6.0), R(A - Av), R(A - Av + 12)))
        al = _area_logo_auto(sup, (0.0, 1.0)) if not sup.is_empty else None
        if al: artF['area_logo'] = al
    pc.art.append(artF)
    if furo == 'nao' and verso == 'curto':
        pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'verso CURTO sem furo (%g mm): so validade/contato em 1-2 linhas; EAN nao cabe; de pe com a frente' % Av})
    else:
      pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': ('verso CURTO (%g mm): so texto curto (validade, contato); EAN so se couber ao lado do furo; ' % Av if verso == 'curto' else '') + 'verso: ingredientes, validade, contato; codigo de barras ao lado do furo so a partir de C 100 (no P com furo euro o EAN nao cabe: usar furo redondo ou tamanho maior); de pe com a frente'})
    if Lt >= 12:
        pc.art.append({'panel': 'T', 'up3d': (0, 0, -1), 'nota': 'topo reto: nome curto ou so cor (visivel de cima na gondola)'})
    elif duplo:   # topo estreito (< 12 mm): sem area segura para texto -> so cor, continuando a cor da Frente
        pc.so_cor = ['T']
        pc.so_cor_info = {'T': {'cor_de': 'F', 'nota': 'topo/lombada estreita (%g mm): so cor / fundo continuo da Frente, sem texto' % Lt}}
    # montagem 3D (o fold3d dobra para longe de quem olha a Frente)
    if duplo:
        pc.box = {'bbox': (0, C, 0, A, -Lt, 0), 'faces': ['z0', 'z1', 'y1'] if verso == 'igual' else ['z1', 'y1']}   # z0 = plano do Verso (atras): verso curto nao cobre a face de tras inteira (de proposito)
    else:
        pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    hF = pc.panels['F'].poly.bounds; hV = pc.panels['V'].poly.bounds   # (banca vinco) mede os poligonos reais
    pc.checks.append(('altura real da Frente = A', hF[3] - hF[1], A, 0.01))
    pc.checks.append(('altura real do Verso = A' if verso == 'igual' else 'altura real do Verso curto = %g' % Av, hV[3] - hV[1], Av, 0.01))
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = [(0, A, '%g' % A)] + ([(A, yT, '%g' % Lt)] if L > 0 else []) + [(yT, yT + Av, '%g' % Av)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
