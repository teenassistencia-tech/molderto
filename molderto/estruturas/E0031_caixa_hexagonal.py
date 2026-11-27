# -*- coding: utf-8 -*-
"""E0031 - Caixa hexagonal (sextavada) com tampa encaixada nas duas pontas. Cartao.
C = medida interna ENTRE FACES paralelas (L = C), A = altura interna. Para doces, sabonete, vela, cha, presente, cosmetico.
Corpo de 6 paredes colado; tampa com lingueta em cima e embaixo (fecho reta = as duas tampas na mesma parede; reversa = em paredes opostas).
Uso: python E0031_caixa_hexagonal.py C L A [t] [--var fecho=reta|reversa] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, cli
from molderto_prisma import prisma, visor_prisma

CODE, SLUG = 'E0031', 'caixa_hexagonal'
SIZES = [(60, 60, 60), (90, 90, 80), (140, 140, 100)]


def build(C, L, A, t=0.4, fecho='reta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 40 <= C <= 300 and A >= 30 and A >= 0.3 * C, 'minimos: C 40 a 300 (entre faces), A >= 30 e A >= 0,3 C'
    r = C / math.sqrt(3)                     # lado interno
    Pin = [(r * math.cos(math.radians(-120 + 60 * k)), r * math.sin(math.radians(-120 + 60 * k))) for k in range(6)]
    st = Structure(CODE, SLUG, 'Caixa hexagonal (sextavada) de tampa encaixada', 'Hexagonal tuck end box', 'Formatos especiais',
                   'prisma hexagonal, tampa encaixada nas 2 pontas (familia ECMA A20)',
                   {'C': C, 'L': C, 'A': A, 'lado_interno': R(r)}, t, 'Cartao duplex/triplex 300 a 350 g', {'fecho': fecho, 'visor': visor},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre paredes). Vincar todas as linhas azuis (as 5 entre paredes dobram 60 graus: pre-dobrar 180 graus e voltar).',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Parede 6. Deixar secar achatado (dobra pelas paredes 1/2 e 4/5).',
                    'Fundo: dobrar as 4 abas de po para dentro, depois a tampa de baixo, e enfiar a lingueta por dentro da parede oposta.',
                    'Encher. Topo: abas de po para dentro, tampa por cima e lingueta por dentro da parede da frente.', 'Fundo encaixado (sem cola): para ate cerca de 300 g de produto; mais pesado, usar fita ou a versao de fundo colado.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Parede 1', 'Wall 1'), 1: ('Parede 2', 'Wall 2'), 2: ('Parede 3', 'Wall 3'), 3: ('Frente', 'Front'), 4: ('Parede 5', 'Wall 5'), 5: ('Parede 6', 'Wall 6')}
    # emenda no vertice 0 (entre Parede 6 e Parede 1); tampa na Parede 1 (tras), lingueta entra na Frente (oposta)
    info = prisma(pc, Pin, A, t, k0=0, hinge=0, tuck=3, fecho=fecho, nomes=nomes, principal=3, Dmax=R(0.42 * C))
    pc.checks.append(('lado vinco a vinco = (C + t)/raiz(3)', info['s'][1], (C + t) / math.sqrt(3), 0.05))
    if visor != 'nao':
        st.montagem.insert(1, visor_prisma(pc, info, visor))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
