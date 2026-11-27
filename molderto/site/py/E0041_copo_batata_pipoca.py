# -*- coding: utf-8 -*-
"""E0041 - Copo de batata frita / pipoca (caixa aberta alta de paredes inclinadas, 4 cantos colados). Cartao para alimentos.
C x L = fundo interno; A = altura vertical interna (no ponto mais alto). Paredes abrem 'inclinacao' graus para fora.
frente=recortada: a Parede frente tem um recorte concavo (boca de 'scoop', facilita pegar a batata); frente=reta: boca reta (pipoca).
Uso: python E0041_copo_batata_pipoca.py C L A [t] [--var frente=recortada|reta] [--var inclinacao=10|graus]"""
import math
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from molderto import Structure, Piece, R, cli
from molderto_inclinada import bandeja_inclinada, finaliza_abas, planos_bandeja

CODE, SLUG = 'E0041', 'copo_batata_pipoca'
SIZES = [(70, 35, 90), (90, 45, 110), (110, 55, 130)]


def recorte_boca(pts, x0, x1, y_rim, prof, rr=3.0):
    """Recorte concavo (arco) na borda livre y = y_rim (material acima, y > y_rim), corda x0..x1, profundidade prof.
    So as 2 quinas onde o arco encontra a borda sao arredondadas (rr); vincos e cantos da base ficam intactos."""
    c = x1 - x0; Rr = (c * c / 4 + prof * prof) / (2 * prof); cx = (x0 + x1) / 2; cy = y_rim - (Rr - prof)
    P = Polygon(pts)
    cut = P.difference(Point(cx, cy).buffer(Rr, 256))
    rounded = cut.buffer(-rr, 64, join_style=1).buffer(rr, 64, join_style=1)
    zone = unary_union([Point(x0, y_rim).buffer(4 * rr), Point(x1, y_rim).buffer(4 * rr)])
    g = cut.difference(zone).union(rounded.intersection(zone)).buffer(0)
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    g = g.buffer(0.05, join_style=2, mitre_limit=10).buffer(-0.05, join_style=2, mitre_limit=10).simplify(0.02)   # tira lasca na emenda da zona arredondada
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]], (cx, cy, Rr)


def build(C, L, A, t=0.4, frente='recortada', inclinacao='10'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    dg = float(inclinacao)
    assert 5 <= dg <= 15, 'inclinacao entre 5 e 15 graus (copo alto)'
    assert C >= 50 and L >= 30 and L <= C and 60 <= A <= 3 * L + 40 and A <= 200, 'minimos: C 50, L 30, L <= C, A de 60 a 3L+40 (max 200)'
    assert frente in ('recortada', 'reta')
    tg = math.tan(math.radians(dg))
    st = Structure(CODE, SLUG, 'Copo de batata frita / pipoca' + (' (frente recortada)' if frente == 'recortada' else ' (boca reta)'),
                   'French fries / popcorn scoop box' + (' (scooped front)' if frente == 'recortada' else ' (straight top)'), 'Alimentos',
                   'copo aberto de paredes inclinadas (tronco de piramide alto), 4 cantos colados (familia ECMA B)',
                   {'C': C, 'L': L, 'A': A, 'boca_C': R(C + 2 * A * tg), 'boca_L': R(L + 2 * A * tg)}, t,
                   'Cartao duplex 300 a 350 g proprio para alimentos com barreira a gordura (PE ou cartao grease-proof)',
                   {'frente': frente, 'inclinacao': inclinacao},
                   ['Vincar todas as linhas azuis.', 'Levantar as 4 paredes (ficam abertas %g graus para fora).' % dg,
                    'Passar cola nas 4 abas (verde) e colar cada uma por DENTRO da parede lateral vizinha (a aba comeca 5 mm abaixo da boca: alinhar as bordas de cima das paredes).',
                    'Cartao com PE: usar hot-melt ou fita dupla face; deixar a area de cola sem verniz. Nao indicado para liquidos (cantos nao sao estanques).',
                    'Deixar secar. Montados, os copos encaixam um dentro do outro para guardar no balcao.'])
    pc = Piece('copo', 'Copo', 'Scoop box')
    Bx = R(C + 3 * t); By = R(L + t); Hw = R(A + t / 2)
    info = bandeja_inclinada(pc, Bx, By, Hw, dg, t, nomes={'PE': ('Parede direita', 'Right wall'), 'PD': ('Parede esquerda', 'Left wall')}, principal='PF')
    hs = info['hs']; a = info['a']
    prof = 0.0
    if frente == 'recortada':
        p = pc.panels['PF']
        rim_w = Bx - 2 * t + 2 * a
        marg = max(14.0, info['g'] + 6.0)          # recorte longe dos cantos (abas de cola e raio R3 da borda)
        corda = R(min(0.62 * rim_w, rim_w - 2 * marg))
        prof = R(min(0.28 * hs, 0.45 * corda, 40.0))
        cx0 = R(Bx / 2 - corda / 2); cx1 = R(Bx / 2 + corda / 2)
        orig = p.cover or p.pts
        p.pts, (ccx, ccy, Rr) = recorte_boca(p.pts, cx0, cx1, -hs, prof)
        p.cover = orig
        pc.checks.append(('recorte da frente: sobra de parede no ponto mais baixo >= 55% da altura', R((hs - prof) / hs), R((hs - prof) / hs) if (hs - prof) / hs >= 0.55 else 0.55, 0.0))
        pc.checks.append(('recorte da frente longe dos cantos (>= 14 mm e >= aba + 6)', R(cx0 - (t - a)), R(cx0 - (t - a)) if cx0 - (t - a) >= marg - 0.01 else marg, 0.0))
    finaliza_abas(pc, [info])
    pl, fc = planos_bandeja(Bx, By, Hw, dg)
    pc.box = {'bbox': (-a, Bx + a, -a, By + a, -Hw, 0), 'faces': [], 'planos3d': pl, 'faces3d': fc}
    pc.so_cor = []
    # fundo: fica por baixo, arte so cor/codigo; logo na frente (com recorte: area segura abaixo do arco) ou no verso (parede mais limpa)
    pc.art[0]['nota'] = 'fundo por baixo (validade, lote, codigo)'
    for ar in pc.art:
        if ar['panel'] == 'PV': ar['nota'] = 'parede do verso: inteira (sem recorte), boa para cardapio/QR'
        if ar['panel'] == 'PF': ar['nota'] = 'parede da frente (face principal da logo; com recorte a logo fica abaixo do arco)'
    pc.checks += [('fundo vinco a vinco C = C + 3t', Bx, C + 3 * t, 0.01), ('fundo vinco a vinco L = L + t', By, L + t, 0.01),
                  ('parede inclinada (vinco a borda) = (A + t/2)/cos', hs, Hw / math.cos(math.radians(dg)), 0.01)]
    # (banca 27/11 23h17, arte) area_logo declarada: faixa da Parede frente abaixo do arco (ou parede inteira na boca reta), recuada 3 mm + 5 mm das abas
    yl = -hs + (prof + 4.0 if frente == 'recortada' else 4.0)
    xl0 = R(t - a * (6.0 / hs) + 5.0); xl1 = R(Bx - xl0)   # (banca arte r2) largura medida no lado ESTREITO (perto do fundo, y = -6), 5 mm da aresta (3 seg + cola)
    for ar in pc.art:
        if ar['panel'] == 'PF':
            ar['area_logo'] = [(xl0, R(-6.0)), (xl1, R(-6.0)), (xl1, R(yl)), (xl0, R(yl))]
    pc.cotas_h = [(-hs, 0, '%.1f' % hs), (0, Bx, '%.1f' % Bx), (Bx, Bx + hs, '%.1f' % hs)]
    pc.cotas_v = [(-hs, 0, '%.1f' % hs), (0, By, '%.1f' % By), (By, By + hs, '%.1f' % hs)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
