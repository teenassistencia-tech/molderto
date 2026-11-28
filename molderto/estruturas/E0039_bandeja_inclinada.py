# -*- coding: utf-8 -*-
"""E0039 - Bandeja de paredes inclinadas (barca / bandeja de delivery, tronco de piramide), 4 cantos colados. Cartao.
Paredes abrem 'inclinacao' graus para fora (empilha uma dentro da outra antes de montar? nao - vai colada; empilha montada).
C x L = fundo interno; A = altura vertical interna. A boca fica maior que o fundo em 2 x A x tan(inclinacao).
Uso: python E0039_bandeja_inclinada.py C L A [t] [--var inclinacao=15|graus]"""
import math
from molderto import Structure, Piece, R, cli
from molderto_inclinada import bandeja_inclinada, finaliza_abas, planos_bandeja

CODE, SLUG = 'E0039', 'bandeja_inclinada'
SIZES = [(100, 70, 35), (150, 100, 45), (200, 140, 55)]


def build(C, L, A, t=0.4, inclinacao='15'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    dg = float(inclinacao)
    assert 5 <= dg <= 30, 'inclinacao entre 5 e 30 graus'
    assert C >= 50 and L >= 40 and L <= C and 15 <= A <= 0.8 * L, 'minimos: C 50, L 40, L <= C, A de 15 a 0,8 L'
    st = Structure(CODE, SLUG, 'Bandeja de paredes inclinadas (barca / delivery)', 'Tapered tray (food boat, glued corners)', 'Bandejas',
                   'bandeja tronco de piramide, 4 cantos colados (familia ECMA B)',
                   {'C': C, 'L': L, 'A': A, 'boca_C': R(C + 2 * A * math.tan(math.radians(dg))), 'boca_L': R(L + 2 * A * math.tan(math.radians(dg)))}, t,
                   'Cartao duplex 300 a 350 g proprio para alimentos (gordura: cartao com barreira ou PE)', {'inclinacao': inclinacao},
                   ['Vincar todas as linhas azuis.', 'Levantar as 4 paredes (ficam abertas %g graus para fora).' % dg,
                    'Passar cola nas 4 abas (verde) e colar cada uma por DENTRO da parede lateral vizinha, alinhando a borda de cima.',
                    'Deixar secar. As bandejas montadas encaixam uma dentro da outra para guardar.'])
    pc = Piece('bandeja', 'Bandeja', 'Tray')
    Bx = R(C + 3 * t); By = R(L + t); Hw = R(A + t / 2)
    info = bandeja_inclinada(pc, Bx, By, Hw, dg, t, nomes={'PE': ('Parede direita', 'Right wall'), 'PD': ('Parede esquerda', 'Left wall')}, principal='PF')   # (banca 27/11, arte) logo na Parede frente
    finaliza_abas(pc, [info])
    pl, fc = planos_bandeja(Bx, By, Hw, dg)
    pc.box = {'bbox': (-info['a'], Bx + info['a'], -info['a'], By + info['a'], -Hw, 0), 'faces': [], 'planos3d': pl, 'faces3d': fc}
    pc.so_cor = []
    pc.checks += [('fundo vinco a vinco C = C + 3t', Bx, C + 3 * t, 0.01), ('fundo vinco a vinco L = L + t', By, L + t, 0.01),
                  ('parede inclinada (vinco a borda) = (A + t/2)/cos', info['hs'], Hw / math.cos(math.radians(dg)), 0.01)]
    b = pc.bounds()
    pc.cotas_h = [(-info['hs'], 0, '%.1f' % info['hs']), (0, Bx, '%.1f' % Bx), (Bx, Bx + info['hs'], '%.1f' % info['hs'])]
    pc.cotas_v = [(-info['hs'], 0, '%.1f' % info['hs']), (0, By, '%.1f' % By), (By, By + info['hs'], '%.1f' % info['hs'])]
    pc.swap_ids('PE', 'PD')   # (28/11, revisao geral) peca vista por baixo: id passa a bater com o nome (PE = Parede esquerda da caixa montada)
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
