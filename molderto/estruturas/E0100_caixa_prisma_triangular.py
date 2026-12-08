# -*- coding: utf-8 -*-
"""E0100 - Caixa prisma triangular deitada (tubo triangular, tipo barra de chocolate), cartao.
Prisma de base TRIANGULO ISOSCELES, DEITADO: os 2 triangulos sao as pontas (tampas encaixadas com lingueta);
a caixa apoia na Base; Frente e Costas inclinadas se encontram na aresta de cima (cumeeira).
C = largura interna da Base, L = comprimento interno (de ponta a ponta), A = altura interna (Base ate a cumeeira).
Equilatero: A = 0,866 C. Tampa das pontas presa na Base; lingueta entra por dentro das Costas; aba de po na Frente.
Construcao da biblioteca molderto_prisma (mesma da E0032/E0064). Uso: barra de chocolate, nougat, trufas em fila,
canetas, cosmeticos, kit presente, lembrancinha.
Uso: python E0100_caixa_prisma_triangular.py C L A [t] [--var visor=nao|retangular]
(banca 08/12 r1: emenda Base/Frente; aba de po minima 120 mm2; trava de friccao retirada - nao engata no triangulo; faixa da logo do visor 0,36 da Frente)"""
import math
from molderto import Structure, Piece, R, rrect, cli
from molderto_prisma import prisma
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0100', 'caixa_prisma_triangular'
SIZES = [(40, 160, 35), (55, 220, 48), (80, 300, 70)]


def build(C, L, A, t=0.4, visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'retangular')
    assert 30 <= C <= 200 and 60 <= L <= 450 and 25 <= A <= 200, 'C de 30 a 200; L de 60 a 450; A de 25 a 200 mm'
    ang = math.degrees(math.atan2(A, C / 2))          # angulo da Frente com a Base
    assert 45 <= ang <= 75, 'inclinacao da Frente %.0f graus (precisa 45 a 75; equilatero = 60): ajuste A (entre %.0f e %.0f para C = %g)' % (
        ang, C / 2 * math.tan(math.radians(45)), C / 2 * math.tan(math.radians(75)), C)
    assert L >= 1.2 * C, 'caixa curta demais: L precisa ser pelo menos 1,2 C (para caixa triangular curta use a E0032)'
    Pin = [(0.0, 0.0), (C, 0.0), (C / 2, A)]          # vista da ponta: x = de tras para a frente, y = para cima
    lado = math.hypot(C / 2, A)
    st = Structure(CODE, SLUG, 'Caixa prisma triangular deitada (tubo triangular)', 'Triangular prism box (triangle tube, lying)', 'Formatos especiais',
                   'prisma de base triangulo isosceles deitado (triangle tube / triangular prism tuck end box), tampas encaixadas nas 2 pontas (familia ECMA A20)',
                   {'C': C, 'L': L, 'A': A, 'lado_inclinado_interno': R(lado), 'inclinacao_frente_graus': R(ang),
                    'posicao_uso': 'DEITADA sobre a Base: no referencial 3D da montagem (faca em z = 0) o eixo -Z e para cima; triangulos = pontas',
                    'para_cima_3d': [0, 0, -1]}, t,
                   'Cartao duplex/triplex 300 a 350 g (cartao proprio para alimentos quando for chocolate/doce sem embalagem primaria); acetato PET 0,2 mm no visor',
                   {'visor': visor},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre Base, Frente e Costas). Vincar todas as linhas azuis.',
                    'Passar cola na aba de cola (verde) e fechar o corpo COM A CAIXA ARMADA (em forma de triangulo): a aba gruda por dentro da Base (canto da frente, embaixo; fica sob o produto). '
                    'Apertar a emenda por dentro ate secar. Um tubo de 3 lados NAO fica achatado depois de colado: guardar planificado e colar na hora de usar.',
                    'Ponta direita: dobrar para dentro a aba de po da Frente, levantar a tampa triangular (presa na Base) e enfiar a lingueta por dentro das Costas (a lingueta desliza junto da parede inclinada ate a tampa assentar na ponta).',
                    'Colocar o produto. Ponta esquerda: aba de po da Frente para dentro, levantar a tampa (presa na Base) e enfiar a lingueta por dentro das Costas.',
                    'A caixa fica DEITADA sobre a Base. Lacre opcional: etiqueta sobre a tampa de uma ponta.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Base', 'Base'), 1: ('Frente', 'Front'), 2: ('Costas', 'Back')}
    # (banca 08/12 r1, vinco) emenda no canto Base/Frente (k0=1): aba de cola por dentro da Base, longe da lingueta que desce pelas Costas;
    # aba de po da Frente mantida ate 120 mm2 (no P ela tinha ~190 e era suprimida)
    info = prisma(pc, Pin, L, t, k0=1, hinge=0, tuck=2, fecho='reta', nomes=nomes, principal=1, Dmax=R(0.45 * min(C, A)), Amin=120.0)
    ids = info['ids']; H = info['H']; X = info['X']; s = info['s']
    pc.panels['TC'].pt, pc.panels['TC'].en = 'Ponta direita (tampa)', 'Right end (lid)'
    pc.panels['TB'].pt, pc.panels['TB'].en = 'Ponta esquerda (tampa)', 'Left end (lid)'
    # ---- arte na posicao DEITADA (para cima = -Z no referencial 3D da montagem)
    # (banca 08/12 r2, arte) com a emenda em k0=1 a raiz da faca e a FRENTE (z = 0): 'para cima' e 'para a frente' reais da caixa deitada
    # calculados pela mesma transformacao da biblioteca (to3: v -> (v.u0, 0, -(v.w0)), u0/w0 do 1o painel)
    import numpy as _np
    from molderto_prisma import _frame
    _a0, u0, w0 = _frame(info['P'], 1)
    v3 = lambda v: tuple(R(float(c)) for c in (_np.array(v) @ u0, 0.0, -(_np.array(v) @ w0)))
    UP = v3((0.0, 1.0))
    FW = v3((1.0, 0.0))
    st.params['para_cima_3d'] = list(UP)
    st.params['posicao_uso'] = 'DEITADA sobre a Base; a faca monta com a Frente em z = 0 (raiz), por isso o para cima real e para_cima_3d (calculado); triangulos = pontas'
    notas = {ids[1]: 'Frente inclinada (face principal da logo); o texto corre ao longo do comprimento, de pe para quem olha a caixa deitada',
             ids[2]: 'Costas inclinadas: texto de pe com a caixa deitada (vista por tras)',
             'TC': 'ponta direita (triangulo): texto de pe com a caixa deitada', 'TB': 'ponta esquerda (triangulo): texto de pe com a caixa deitada'}
    for a in pc.art:
        p = a['panel']
        if p == ids[0]:
            a['up3d'] = FW; a['principal'] = False
            a['nota'] = 'Base (fica embaixo): texto de pe com a caixa tombada para tras (dados, codigo de barras)'
        elif p in notas:
            a['up3d'] = UP; a['principal'] = (p == ids[1]); a['nota'] = notas[p]
    # ---- Frente: x da faca vai do pe (Base) para a cumeeira = para cima na caixa deitada
    xa, w = X[1], s[1]
    p1 = [a for a in pc.art if a['panel'] == ids[1]][0]
    m_y = R(max(8.0, 0.06 * H))                    # margens nas pontas (abas de po vincam ali)
    if visor == 'retangular':
        band = R(max(25.0, 0.36 * w)) if w >= 55 else None
        m_b = R(max(8.0, 0.12 * w))
        assert band is not None, 'visor: Frente estreita demais (%.0f mm; minimo 55). Aumente C ou A.' % w
        # janela embaixo (perto da Base, onde o triangulo e largo), faixa da logo em cima? nao: em cima a face estreita fica
        # perto da cumeeira; a logo vai na faixa de BAIXO (larga) e a janela em cima ate 'm_top' da cumeeira
        m_top = R(max(8.0, 0.10 * w))
        x0, x1 = xa + band, xa + w - m_top
        y0, y1 = m_y, H - m_y
        assert x1 - x0 >= 20 and y1 - y0 >= 40, 'visor: Frente pequena demais (janela %.0f x %.0f; minimo 20 x 40 mm). Aumente A ou C.' % (x1 - x0, y1 - y0)
        pts = rrect(x0, y0, x1, y1, 4.0)
        pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        lx0, lx1 = xa + 3.0 + t, x0 - 3.0
        assert lx1 - lx0 >= 18, 'visor: sobra menos de 18 mm para a logo abaixo da janela. Aumente A.'
        sl_ = math.floor(min(6.0, band - 3.0 - 1.0)); sy = math.floor(min(6.0, m_y - 3.0))
        st.montagem.insert(1, 'Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela, %g mm maior que a janela nos lados compridos '
                              'e %g mm nas pontas (nao pode chegar nos vincos nem nas abas de po).' % (min(sl_, R(m_top - 3.0)), sy))
        st.params['janela_mm'] = [R(x1 - x0), R(y1 - y0)]
        ly0, ly1 = 3.0 + t + m_y - 3.0, H - m_y
    else:
        hh = min(w - 2 * (3.0 + t), 0.6 * w)
        ww = min(H - 2 * (3.0 + t) - 2 * (m_y - 3.0), 4.0 * hh)
        lx0, lx1 = xa + (w - hh) / 2, xa + (w + hh) / 2
        ly0, ly1 = (H - ww) / 2, (H + ww) / 2
    p1['area_logo'] = [(R(lx0), R(ly0)), (R(lx1), R(ly0)), (R(lx1), R(ly1)), (R(lx0), R(ly1))]
    pc.checks.append(('Frente = Costas (triangulo isosceles)', s[1], s[2], 0.01))
    pc.checks.append(('comprimento (tampa a tampa) = L + 2t', H, L + 2 * t, 0.01))
    from shapely.geometry import Polygon as _Pg
    bx = _Pg(Pin).buffer(t, join_style=2, mitre_limit=10).bounds
    st.params['caixa_por_fora_mm'] = [R(bx[2] - bx[0]), R(L + 2 * t), R(bx[3] - bx[1])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
