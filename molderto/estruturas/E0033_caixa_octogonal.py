# -*- coding: utf-8 -*-
"""E0033 - Caixa octogonal (oitavada) com tampa encaixada nas duas pontas. Cartao.
C = medida interna ENTRE FACES paralelas (L = C), A = altura interna. Para doces, sabonete, vela, cha, presente, cosmetico.
Corpo de 8 paredes colado; tampa com lingueta em cima e embaixo (fecho reta = as duas tampas na mesma parede; reversa = em paredes opostas).
Uso: python E0033_caixa_octogonal.py C L A [t] [--var fecho=reta|reversa] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, cli
from molderto_prisma import prisma, visor_prisma

CODE, SLUG = 'E0033', 'caixa_octogonal'
SIZES = [(70, 70, 60), (100, 100, 80), (160, 160, 100)]


def build(C, L, A, t=0.4, fecho='reta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 40 <= C <= 300 and A >= 30 and A >= 0.3 * C, 'minimos: C 40 a 300 (entre faces), A >= 30 e A >= 0,3 C'
    r = C / 2 / math.cos(math.radians(22.5))   # raio do vertice
    Pin = [(r * math.cos(math.radians(-112.5 + 45 * k)), r * math.sin(math.radians(-112.5 + 45 * k))) for k in range(8)]
    st = Structure(CODE, SLUG, 'Caixa octogonal (oitavada) de tampa encaixada', 'Octagonal tuck end box', 'Formatos especiais',
                   'prisma octogonal, tampa encaixada nas 2 pontas (familia ECMA A20)',
                   {'C': C, 'L': C, 'A': A, 'lado_interno': R(C * math.tan(math.radians(22.5)))}, t, 'Cartao duplex/triplex 300 a 350 g', {'fecho': fecho, 'visor': visor},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre paredes). Vincar todas as linhas azuis (as 7 entre paredes dobram 45 graus: pre-dobrar 180 graus e voltar).',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Parede 8. Deixar secar achatado (dobra pelas paredes 1/2 e 5/6).',
                    'Fundo: dobrar as 6 abas de po para dentro, depois a tampa de baixo, e enfiar a lingueta por dentro da parede oposta.',
                    'Encher. Topo: abas de po para dentro, tampa por cima e lingueta por dentro da parede da frente.', 'Fundo encaixado (sem cola): para ate cerca de 300 g de produto; mais pesado, usar fita ou a versao de fundo colado.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {i: ('Parede %d' % (i + 1), 'Wall %d' % (i + 1)) for i in range(8)}; nomes[4] = ('Frente', 'Front')
    # emenda no vertice 0 (entre Parede 8 e Parede 1); tampa na Parede 1 (tras), lingueta entra na Frente (oposta)
    info = prisma(pc, Pin, A, t, k0=0, hinge=0, tuck=4, fecho=fecho, nomes=nomes, principal=4, Dmax=R(min(0.42 * C, C / 2 - 10)))
    pc.checks.append(('lado vinco a vinco = (C + t) tan 22,5', info['s'][1], (C + t) * math.tan(math.radians(22.5)), 0.05))
    if visor != 'nao':
        st.montagem.insert(1, visor_prisma(pc, info, visor))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
