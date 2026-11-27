# -*- coding: utf-8 -*-
"""E0034 - Caixa pentagonal (5 lados) com tampa encaixada nas duas pontas. Cartao.
C = diametro do circulo que cabe dentro (2 x apotema interna; L = C), A = altura interna. Para doces, sabonete, vela, cha, presente, cosmetico.
Corpo de 5 paredes colado; tampa com lingueta em cima e embaixo (fecho reta = as duas tampas na mesma parede; reversa = tampa de baixo na Frente).
Uso: python E0034_caixa_pentagonal.py C L A [t] [--var fecho=reta|reversa] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, cli
from molderto_prisma import prisma, visor_prisma

CODE, SLUG = 'E0034', 'caixa_pentagonal'
SIZES = [(60, 60, 60), (90, 90, 80), (140, 140, 100)]


def build(C, L, A, t=0.4, fecho='reta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 40 <= C <= 300 and A >= 30 and A >= 0.3 * C, 'minimos: C 40 a 300 (circulo interno), A >= 30 e A >= 0,3 C'
    r = C / 2 / math.cos(math.radians(36))           # raio do vertice (interno)
    lado = C * math.tan(math.radians(36))            # lado interno
    Pin = [(r * math.cos(math.radians(-126 + 72 * k)), r * math.sin(math.radians(-126 + 72 * k))) for k in range(5)]
    st = Structure(CODE, SLUG, 'Caixa pentagonal (5 lados) de tampa encaixada', 'Pentagon tuck end box', 'Formatos especiais',
                   'prisma pentagonal, tampa encaixada nas 2 pontas (familia ECMA A20)',
                   {'C': C, 'L': C, 'A': A, 'lado_interno': R(lado)}, t, 'Cartao duplex/triplex 300 a 350 g', {'fecho': fecho, 'visor': visor},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre paredes). Vincar todas as linhas azuis (as 4 entre paredes dobram 72 graus: pre-dobrar 180 graus e voltar).',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Parede 5. Deixar secar achatado.',
                    'Fundo: dobrar as abas de po para dentro, depois a tampa de baixo, e enfiar a lingueta por dentro da %s.' % ('Frente' if fecho == 'reta' else 'Parede 1'),
                    'Encher. Topo: abas de po para dentro, tampa por cima e lingueta por dentro da Frente.',
                    'Fundo encaixado (sem cola): para ate cerca de 300 g de produto; mais pesado, usar fita ou a versao de fundo colado.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Parede 1', 'Wall 1'), 1: ('Parede 2', 'Wall 2'), 2: ('Frente', 'Front'), 3: ('Parede 4', 'Wall 4'), 4: ('Parede 5', 'Wall 5')}
    # emenda no vertice 0 (entre Parede 5 e Parede 1); tampa na Parede 1, lingueta entra na Frente (aresta 2, nao vizinha)
    info = prisma(pc, Pin, A, t, k0=0, hinge=0, tuck=2, fecho=fecho, nomes=nomes, principal=2, Dmax=R(min(0.42 * C, C / 2 - 8)))
    pc.checks.append(('lado vinco a vinco = (C + t) tan 36', info['s'][1], (C + t) * math.tan(math.radians(36)), 0.05))
    if visor != 'nao':
        st.montagem.insert(1, visor_prisma(pc, info, visor))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
