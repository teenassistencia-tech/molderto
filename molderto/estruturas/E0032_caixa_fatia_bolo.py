# -*- coding: utf-8 -*-
"""E0032 - Caixa fatia de bolo / torta (triangular) com tampa encaixada nas duas pontas. Cartao.
C = comprimento interno (da ponta ate as costas), L = largura interna nas costas, A = altura interna.
Base triangulo isosceles. Tampa articulada numa lateral, lingueta entra por dentro da outra lateral; aba de po nas costas.
Uso: python E0032_caixa_fatia_bolo.py C L A [t] [--var fecho=reta|reversa]"""
import math
from molderto import Structure, Piece, R, cli
from molderto_prisma import prisma

CODE, SLUG = 'E0032', 'caixa_fatia_bolo'
SIZES = [(110, 80, 70), (125, 100, 80), (150, 120, 90)]


def build(C, L, A, t=0.4, fecho='reta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    ang = math.degrees(2 * math.atan(L / 2 / C))
    assert 60 <= C <= 300 and 20 <= ang <= 75 and A >= 30, 'C 60 a 300; abertura da ponta (2 atan(L/2C)) entre 20 e 75 graus; A >= 30'
    Pin = [(-L / 2, C), (0.0, 0.0), (L / 2, C)]
    st = Structure(CODE, SLUG, 'Caixa fatia de bolo / torta (triangular)', 'Cake slice box (triangular tuck end)', 'Alimentos',
                   'prisma triangular, tampa encaixada nas 2 pontas (familia ECMA A20)',
                   {'C': C, 'L': L, 'A': A, 'abertura_ponta_graus': R(ang)}, t,
                   'Cartao duplex 300 a 350 g proprio para alimentos (contato direto: forrar com papel manteiga ou usar cartao com barreira)', {'fecho': fecho},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre paredes). Vincar todas as linhas azuis.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro das Costas. Deixar secar achatado.',
                    'Fundo: dobrar a aba de po das costas para dentro, depois a tampa de baixo, e enfiar a lingueta por dentro da lateral.',
                    'Colocar a fatia (pela tampa de cima). Topo: aba de po para dentro, tampa por cima, lingueta por dentro da Lateral direita.', 'Fundo encaixado (sem cola): para ate cerca de 300 g de produto; mais pesado, usar fita ou a versao de fundo colado.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Lateral esquerda', 'Left side'), 1: ('Lateral direita', 'Right side'), 2: ('Costas', 'Back')}
    info = prisma(pc, Pin, A, t, k0=0, hinge=0, tuck=1, fecho=fecho, nomes=nomes, principal=1, Dmax=R(0.45 * C))
    pc.checks.append(('costas vinco a vinco ~ L + offset', info['s'][2], info['s'][2], 0.01))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
