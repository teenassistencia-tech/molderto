# -*- coding: utf-8 -*-
"""E0049 - Porta-cartao dobrado (porta gift card / cartao-presente / cartao de visita / ingresso).
Capa + contracapa com 1 vinco (L = 0) ou lombada de 2 vincos (L >= 3). O cartao fica preso por dentro da contracapa
por cortes diagonais que abracam os cantos (sem cola). Cartao 250-350 g.
C x A = cartao guardado (credito/gift card 85,6 x 54; visita 90 x 50); L = lombada (0 = dobra simples so para cartao de papel; gift card de PVC: L = 1 -> vinco duplo).
Uso: python E0049_porta_cartao.py C L A [t] [--var fixacao=4cantos|2cantos] [--var cantos=arredondado|reto]"""
import math
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0049', 'porta_cartao'
SIZES = [(85.6, 1, 54), (90, 0, 50), (100, 4, 70)]
MARGEM = 6.0       # (banca corte) borda de 6 mm: 85,6 x 54 cabe 4 por A4 (com 8 cabiam 2)
K7, EXT = 7.0, 2.0  # corte a 45 graus atravessando o canto: catetos de 7 mm + 2 mm de cada lado (mesma regra aprovada na E0023)


def build(C, L, A, t=0.4, fixacao='4cantos', cantos='arredondado'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fixacao in ('4cantos', '2cantos') and cantos in ('arredondado', 'reto')
    assert 40 <= C <= 200 and 30 <= A <= 150, 'cartao entre 40 x 30 e 200 x 150 mm'
    assert L == 0 or L >= 0.8, 'lombada: 0 (dobra simples, cartao de papel) ou >= 0,8 mm (vinco duplo; gift card de PVC 0,76 mm: L = 1)'
    Wp = R(C + 2 * MARGEM + 1.0)      # +1 mm: folga lateral do cartao (entra sem empenar a capa)
    Hp = R(A + 2 * MARGEM + 1.0)
    Ws = R(L + t) if L > 0 else 0.0
    st = Structure(CODE, SLUG, 'Porta-cartão dobrado (gift card / cartão-presente)', 'Folded card holder (gift card wallet)', 'Envelopes',
                   'porta-cartao / gift card holder (capa dobrada + cortes de canto)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 250 a 350 g (couche com laminacao opcional)',
                   {'fixacao': fixacao, 'cantos': cantos},
                   ['Vincar a(s) linha(s) azul(is) da dobra' + (' (as 2 da lombada).' if L > 0 else '.'),
                    'Abrir o porta-cartao com o lado sem impressao para cima.',
                    ('Encaixar os cantos do cartao nos 4 cortes diagonais da contracapa (primeiro os de cima, depois curvar levemente o cartao e encaixar os de baixo).' if fixacao == '4cantos'
                     else 'Encaixar o canto superior do cartao no corte de cima e depois, curvando levemente o cartao, o canto inferior no corte de baixo.'),
                    'Fechar dobrando no vinco: o cartao fica por dentro, protegido pela capa.',
                    'Fibra do cartao PERPENDICULAR ao vinco; capa com cor chapada: laminar ou usar no maximo 300 g (vinco de 180 graus racha a tinta). Gift card de PVC: lombada L = 1 (vinco duplo), senao a capa fica entreaberta.',
                    'Interior (lado do cartao) sai sem impressao em grafica de 1 lado; impressao frente e verso: arte interna centrada no cartao fica coberta.'])
    pc = Piece('porta', 'Porta-cartao', 'Card holder')
    r = 4.0 if cantos == 'arredondado' else 0.0
    # vista de fora: Contracapa (V) | [Lombada] | Capa (F)
    vp = rect(0, 0, Wp, Hp)
    if r: vp = fillet(vp, {0: r, 3: r})
    pc.add('V', 'Contracapa (cartao por dentro)', 'Back cover (card inside)', 'face', vp)
    xF = Wp
    if Ws:
        pc.add('S', 'Lombada', 'Spine', 'spine', rect(Wp, 0, R(Wp + Ws), Hp), 'V', [(Wp, 0), (Wp, Hp)], 90)
        xF = R(Wp + Ws)
    fp = rect(xF, 0, R(xF + Wp), Hp)
    if r: fp = fillet(fp, {1: r, 2: r})
    pc.add('F', 'Capa (frente)', 'Front cover', 'face', fp, 'S' if Ws else 'V', [(xF, 0), (xF, Hp)], 90)
    pc.panels['V'].cover = rect(0, 0, Wp, Hp); pc.panels['F'].cover = rect(xF, 0, R(xF + Wp), Hp)   # canto arredondado nao e buraco
    if not Ws:
        pc.panels['F'].angle = 90.0
    # cortes de canto do cartao (na contracapa; centro do cartao = centro do painel)
    cx, cy = Wp / 2, Hp / 2
    cw, chh = C, A
    cantos_l = [(-1, -1), (1, -1), (-1, 1), (1, 1)] if fixacao == '4cantos' else [(-1, -1), (1, 1)]
    for sx, sy in cantos_l:
        kx, ky = cx + sx * cw / 2, cy + sy * chh / 2
        p1 = (kx - sx * K7, ky); p2 = (kx, ky - sy * K7)
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]; n = math.hypot(dx, dy)
        ux, uy = dx / n * EXT, dy / n * EXT
        a = (R(p1[0] - ux), R(p1[1] - uy)); b = (R(p2[0] + ux), R(p2[1] + uy))
        # (banca corte) pontas com gancho em arco R1 curvando para o centro do painel: o rasgo nao corre ao forcar o 4o canto
        def gancho(pt, sgn):
            vx, vy = (b[0] - a[0]) / n, (b[1] - a[1]) / n          # direcao do corte (unitaria; |ab| = n + 2 EXT, mas so a direcao importa)
            m_ = math.hypot(vx, vy); vx, vy = vx / m_, vy / m_
            ox, oy = sx, sy                                         # sentido do canto do cartao
            px, py = (-vy, vx) if (-vy * ox + vx * oy) < 0 else (vy, -vx)   # gancho curva para DENTRO (longe da borda)
            ccx, ccy = pt[0] + px * 1.0, pt[1] + py * 1.0
            th0 = math.atan2(pt[1] - ccy, pt[0] - ccx)
            return [(R(ccx + math.cos(th0 + sgn * k * math.pi / 8)), R(ccy + math.sin(th0 + sgn * k * math.pi / 8))) for k in range(1, 5)]
        ga = gancho(a, 1); gb = gancho(b, -1)
        # escolhe o sentido do arco que avanca para fora do segmento (afasta-se do outro extremo)
        def fora(pt, g, other): return math.hypot(g[-1][0] - other[0], g[-1][1] - other[1]) > math.hypot(pt[0] - other[0], pt[1] - other[1])
        if not fora(a, ga, b): ga = gancho(a, -1)
        if not fora(b, gb, a): gb = gancho(b, 1)
        pc.extra_cuts.append({'pts': list(reversed(ga)) + [a, b] + gb, 'closed': False, 'nome': 'corte do canto do cartao (pontas com gancho R1)'})
        xs_ = [a[0], b[0]]; ys_ = [a[1], b[1]]
        pc.no_art.append({'poly': rect(min(xs_) - 2, min(ys_) - 2, max(xs_) + 2, max(ys_) + 2), 'motivo': 'corte do canto do cartao (texto cortado ao meio)', 'tipo': 'evitar_texto'})
    lw = R(0.6 * (Wp - 6)); lh = R(min(25.0, 0.36 * (Hp - 6)))
    lx0 = R(xF + (Wp - lw) / 2); ly1 = R(Hp - 3 - 0.08 * Hp); 
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': rect(lx0, R(ly1 - lh), R(lx0 + lw), ly1),
                   'nota': 'capa: logo e "Vale-presente" / nome da loja'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'contracapa: endereco, redes, validade (evitar texto sobre os cortes)'})
    if Ws >= 6:
        pc.art.append({'panel': 'S', 'up3d': (0, 1, 0), 'nota': 'lombada: texto deitado'})
    elif Ws:
        pc.so_cor.append('S')
    # montagem virtual: sem lombada = meio aberto (capa a 90 graus, plano x = Wp); com lombada = fechado (2 x 90 graus)
    if Ws:
        pc.box = {'bbox': (0, Wp, 0, Hp, -Ws, 0), 'faces': ['z0', 'z1', 'x1']}   # fechado: capa paralela a contracapa, lombada em x = Wp
    else:
        pc.box = {'bbox': (0, Wp, 0, Hp, -Wp, 0), 'faces': ['z1', 'x1']}
    # distancia minima dos cortes ate a borda do painel
    from shapely.geometry import Polygon as _P, LineString as _L
    dmin = min(_P(vp).exterior.distance(_L(c['pts'])) for c in pc.extra_cuts)
    pc.checks += [('painel = cartao + 2 x 6 + 1 (folga)', Wp, C + 13, 0.01), ('altura = cartao + 2 x 6 + 1', Hp, A + 13, 0.01),
                  ('corte de canto (com gancho) a >= 4 mm da borda (nao rasga ate a borda)', min(dmin, 4.0), 4.0, 0.01)]
    if Ws: pc.checks.append(('lombada vinco a vinco = L + t', Ws, L + t, 0.01))
    pc.cotas_h = [(0, Wp, '%g' % Wp)] + ([(Wp, xF, '%g' % Ws)] if Ws else []) + [(xF, R(xF + Wp), '%g' % Wp)]
    pc.cotas_v = [(0, Hp, '%g' % Hp)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
