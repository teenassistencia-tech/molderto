# -*- coding: utf-8 -*-
"""E0036 - Caixa de papelao ondulado de tampa encaixada nas 2 pontas (FEFCO 0215: emenda colada, tampa + lingueta + abas de po
em cima e embaixo). fecho=reta (as 2 tampas saem do Verso) | reversa (fundo sai da Frente).
Papelao micro-ondulado onda E (1,5 mm) ou onda B (3 mm). C x L x A = medida interna.
Uso: python E0036_papelao_tampa_encaixada.py C L A [t] [--var fecho=reta|reversa]"""
from molderto import Structure, Piece, R, cli
from molderto_rsc import corpo_ondulado
from molderto_pecas import fecho_tampa

CODE, SLUG = 'E0036', 'papelao_tampa_encaixada'
SIZES = [(150, 80, 100), (220, 120, 160), (300, 150, 250)]


def build(C, L, A, t=1.5, fecho='reta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('reta', 'reversa')
    assert C >= 70 and L >= 40 and A >= 60, 'minimos: C 70, L 40, A 60 mm'
    st = Structure(CODE, SLUG, 'Caixa de papelao de tampa encaixada', 'Corrugated tuck end box', 'Papelao ondulado', 'FEFCO 0215',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao micro-ondulado onda E (1,5 mm) ou onda B (3 mm, use t = 3)', {'fecho': fecho},
                   ['Vincar todas as linhas azuis (vinco de ondulado). Onda VERTICAL na faca (paralela aos vincos dos paineis).',
                    'Colar (PVA/hot-melt) ou grampear a aba de emenda por DENTRO da Lateral direita e fechar o corpo.',
                    'Fundo: dobrar as 2 abas de po, depois a tampa do fundo (sai do %s) e enfiar a lingueta por dentro do %s.' % (('Verso', 'Frente') if fecho == 'reta' else ('Frente', 'Verso')),
                    'Colocar o produto.', 'Topo: abas de po, tampa (sai do Verso) e lingueta por dentro da Frente.',
                    'Corte em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; onda E tambem corta em plotter de mesa com lamina para papelao.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Hh = R(A + 3 * t)
    bot = {'V': 0.0, 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    top = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_ondulado(pc, C, L, A, t, bot, top)
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', True, ('Tampa', 'Lid'), (0, 0, 1), ondulado=True)
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V' if fecho == 'reta' else 'F', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1), ondulado=True)
    assert 2 * f['Tk'] + 4 <= A, 'altura pequena demais para as duas linguetas'
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'],
              'bbox_cobertura': (0, Wc, R(t), R(Hh - t), -Wl, 0)}   # laterais vincam 1t para dentro em cada ponta (aba de po sob a tampa)
    pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01))
    pc.checks.append(('altura planificada = A + 3t + 2(L + lingueta)', pc.bounds()[3] - pc.bounds()[1], Hh + 2 * (f['Dl'] + f['Tk']), 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
