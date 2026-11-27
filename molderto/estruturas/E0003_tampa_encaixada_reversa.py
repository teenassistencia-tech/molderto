# -*- coding: utf-8 -*-
"""E0003 - Caixa de tampa encaixada reversa (Reverse Tuck End, ECMA A20.20.01.01).
A tampa de cima sai do Verso e a de baixo sai da Frente (aproveita melhor a folha). Cartao.
Uso: python E0003_tampa_encaixada_reversa.py C L A [t] [--var visor=retangular|redondo] [--var trava=nao]"""
from molderto import Structure, Piece, R, cli
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor

CODE, SLUG = 'E0003', 'tampa_encaixada_reversa'
SIZES = [(40, 40, 100), (60, 45, 140), (90, 60, 200)]


def build(C, L, A, t=0.4, visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 25 and L >= 15 and A >= 30, 'minimos: C 25, L 15, A 30 mm'
    Hh = R(A + 3 * t)   # abas de po 1t abaixo da tampa em cima e embaixo + 1t de folga de altura
    st = Structure(CODE, SLUG, 'Caixa de tampa encaixada reversa', 'Reverse tuck end box', 'Tampa encaixada', 'ECMA A20.20.01.01',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 g', {'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis.', 'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Fundo: dobrar as duas abas de po, depois a tampa do fundo (sai da Frente) e encaixar a lingueta por dentro do Verso.',
                    'Colocar o produto.', 'Topo: abas de po, tampa (sai do Verso) e lingueta por dentro da Frente.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    tr = trava != 'nao'
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', tr, ('Tampa', 'Lid'), (0, 0, 1))
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'F', 0.0, -1, '2', tr, ('Fundo', 'Bottom'), (0, 0, -1))
    assert f['Tk'] + 4 <= A, 'altura pequena demais para a lingueta'
    if visor != 'nao': add_visor(pc, xs, 0.0, Hh, visor)
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01))
    pc.checks.append(('altura planificada = A + 3t + 2(L + lingueta)', pc.bounds()[3] - pc.bounds()[1], Hh + 2 * (f['Dl'] + f['Tk']), 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
