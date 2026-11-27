# -*- coding: utf-8 -*-
"""E0012 - Bandeja aberta de cantos colados (tray, 4 abas de cola). Cartao. Para doces, kits, organizador, base de expositor.
C x L x A = medida interna. Uso: python E0012_bandeja_cantos_colados.py C L A [t] [--var recorte=nao|dedo]"""
import math
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja, recorte_meia_lua

CODE, SLUG = 'E0012', 'bandeja_cantos_colados'
SIZES = [(80, 80, 25), (150, 100, 30), (250, 180, 40)]


def build(C, L, A, t=0.4, recorte='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 30 and A >= 12, 'minimos: C 40, L 30, A 12 mm'
    st = Structure(CODE, SLUG, 'Bandeja aberta de cantos colados', 'Open tray (glued corners)', 'Bandejas', 'bandeja colada (ECMA B, 4 cantos)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 400 g', {'recorte': recorte},
                   ['Vincar todas as linhas azuis.', 'Levantar as 4 paredes.',
                    'Passar cola no lado impresso das 4 abas de canto e grudar cada uma por dentro da parede esquerda/direita.',
                    'Segurar 30 s cada canto ate pegar. (Bandeja com mais de 200 mm: cartao 400 g ou a E0009 de parede dupla.)'])
    pc = Piece('bandeja', 'Bandeja', 'Tray')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    if recorte == 'dedo':
        for wid in ('PF', 'PV'):
            p = pc.panels[wid]
            yfree = -Hw if wid == 'PF' else By + Hw
            r = R(min(15.0, 0.12 * Bx + 5, 0.45 * Hw))
            p.cover = p.pts
            p.pts = recorte_meia_lua(p.pts, Bx / 2, yfree, r, 2.0)
            pc.no_art.append({'poly': [(R(Bx / 2 + (r + 0.5) * math.cos(k * math.pi / 20)), R(yfree + (r + 0.5) * math.sin(k * math.pi / 20))) for k in range(40)], 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.checks.append(('recorte de dedo nao passa da metade da parede', min(r, 0.5 * Hw), r, 0.01))
    # interior visivel (bandeja aberta): a arte externa vai nas paredes por fora; o fundo por baixo
    pc.art[0]['nota'] = 'face de BAIXO (externa); a bandeja e aberta: o interior e o verso do cartao (impressao so frente)'
    pc.art[1]['principal'] = True
    pc.art[1]['nota'] = 'parede da frente (face principal da logo)'
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
