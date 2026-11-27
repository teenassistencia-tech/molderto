# -*- coding: utf-8 -*-
"""E0020 - Caixa cofrinho (tampa encaixada com fenda de moeda/nota). Cartao.
Corpo colado de 4 paineis + tampa encaixada em cima (com a fenda) e embaixo (por onde se tira o dinheiro).
Uso: lembrancinha, campanha, escola, festa, dia das criancas. C x L x A = interna.
Uso: python E0020_caixa_cofrinho.py C L A [t] [--var fenda=moeda|nota] [--var trava=sim|nao]"""
from molderto import Structure, Piece, R, rrect, cli
from shapely.geometry import Polygon as _P, box as _bx, Point as _Pt
from molderto_pecas import corpo_tubo, fecho_tampa

CODE, SLUG = 'E0020', 'caixa_cofrinho'
SIZES = [(60, 60, 80), (80, 60, 120), (100, 80, 150)]


def build(C, L, A, t=0.4, fenda='moeda', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 40 and A >= 60, 'minimos: C 50, L 40, A 60 mm'
    if fenda == 'nota': assert C >= 90, 'fenda de nota (75 x 5 mm) pede C >= 90'
    Hh = R(A + 3 * t)
    st = Structure(CODE, SLUG, 'Caixa cofrinho (fenda de moeda ou nota)', 'Money box (coin or note slot)', 'Formatos especiais',
                   'ECMA A20 (tampa encaixada) + fenda',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 350 g (A >= 120: triplex 350-400 g); fibra perpendicular aos vincos verticais do corpo', {'fenda': fenda, 'trava': trava},
                   ['Vincar todas as linhas azuis.', 'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Topo (lado da fenda): dobrar as abas de po, fechar a tampa e encaixar a lingueta por dentro da Frente. Pode colar a lingueta para ficar lacrado.',
                    'Fundo: abas de po, tampa e lingueta do mesmo jeito; e por ele que se tira o dinheiro.',
                    'Moedas e notas entram pela fenda da tampa de cima (as abas de po de cima tem um entalhe que deixa a fenda livre).',
                    'Capacidade recomendada: ate ~1 kg de moedas. Para mais peso, colar a lingueta do fundo (abre rasgando) e usar triplex 350-400 g.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    tr = trava != 'nao'
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', tr, ('Tampa com fenda', 'Slotted lid'), (0, 0, 1), art=False)
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', tr, ('Fundo (abre)', 'Bottom (opens)'), (0, 0, -1))
    assert 2 * f['Tk'] + 4 <= A, 'altura pequena demais para as duas linguetas'
    # fenda no centro da tampa de cima, no sentido do comprimento C (moeda de ate 27 mm; nota dobrada)
    fw, fh = (32.0, 5.0) if fenda == 'moeda' else (75.0, 5.0)     # (rodada 5, corte) fenda de moeda 5 mm (R2,5): refugo sai limpo na faca
    cx = R((xs[0] + xs[1]) / 2); cy = R(Hh + f['Dl'] / 2)
    slot = rrect(cx - fw / 2, cy - fh / 2, cx + fw / 2, cy + fh / 2, fh / 2 - 0.01)
    pc.extra_cuts.append({'pts': slot, 'closed': True, 'nome': 'fenda'})
    pc.no_art.append({'poly': slot, 'motivo': 'fenda (abertura)', 'tipo': 'proibido'})
    # (rodada 5, vinco + corte) degrau/entalhe na ponta das 2 abas de po de cima: sem ele as abas tapam a fenda (vao de 2,4 mm)
    wn = R(fh + 4.0); u_s = R(f['Dl'] / 2 + t)
    prof = R(f['Dd'] - (Wc / 2 - fw / 2 - 2.0))
    yD = R(Hh - t)
    for sid, x_ls, su in (('LE', xs[1], 1), ('LD', xs[4], -1)):
        p = pc.panels['AP1' + sid]
        xc = x_ls + su * u_s
        # degrau: tudo do lado da tampa ate a borda de la do entalhe sai (sem sobrar lasca fina entre o entalhe e o chanfro)
        xe = xc + su * wn / 2
        xa_, xb_ = (min(x_ls - su * 50, xe), max(x_ls - su * 50, xe))
        U = _bx(xa_, yD + f['Dd'] - prof, xb_, yD + f['Dd'] + 5)
        g = p.poly.difference(U)
        g = g.buffer(-1.5, join_style=1).buffer(1.5, join_style=1).union(g.buffer(-0.01)).buffer(0) if False else g
        zone = _bx(xc - wn - 4, yD + f['Dd'] - prof - 4, xc + wn + 4, yD + f['Dd'] + 1)
        gr = g.buffer(-2.0, join_style=1).buffer(2.0, join_style=1).buffer(2.0, join_style=1).buffer(-2.0, join_style=1)   # R2 nos cantos do degrau
        g = g.difference(zone).union(gr.intersection(zone)).buffer(0)
        if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
        p.pts = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
        pc.no_art[[i for i, n in enumerate(pc.no_art) if n['motivo'].startswith('aba escondida (fica sob a tampa)')][0 if sid == 'LE' else 1]]['poly'] = p.pts
    pc.checks.append(('entalhe das abas de po libera a fenda inteira (+2 mm de cada ponta)', R(prof - (f['Dd'] - (Wc / 2 - fw / 2))), 2.0, 0.01))
    pc.checks.append(('entalhe mais largo que a fenda (+2 mm de cada lado)', R(wn - fh), 4.0, 0.01))
    pc.checks.append(('fenda cabe na tampa com 6 mm de sobra de cada lado', min(Wc - 2 * f['e'] - fw, 99), max(12.0, min(Wc - 2 * f['e'] - fw, 99)), 0.01))
    pc.checks.append(('fenda cabe na profundidade da tampa com 5 mm de sobra', min(f['Dl'] - fh, 99), max(10.0, min(f['Dl'] - fh, 99)), 0.01))
    pc.art.append({'panel': 'T1', 'up3d': (0, 0, 1), 'nota': 'tampa de cima com fenda: texto de pe para quem olha a Frente; a fenda fica a 3 mm da arte'})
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
