# -*- coding: utf-8 -*-
"""E0007 - Caixa tampa e fundo (2 pecas, cantos colados / lid and base). Cartao.
C x L x A = medida interna do FUNDO. A tampa veste o fundo por fora com 0,5 mm de folga por lado (0,75 se C > 200).
Uso: python E0007_tampa_e_fundo.py C L A [t] [--var tampa=altura_em_mm|total]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0007', 'tampa_e_fundo'
SIZES = [(100, 100, 40), (150, 100, 50), (220, 160, 60)]


def build(C, L, A, t=0.4, tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 30 and A >= 15, 'minimos: C 40, L 30, A 15 mm'
    At = R(max(15, round(0.5 * A))) if tampa == 'auto' else (A if tampa == 'total' else float(tampa))
    folga = 1.0 if C <= 200 else 1.5        # folga total (0,5 mm por lado; 0,75 em caixa grande para nao fazer efeito pistao)
    st = Structure(CODE, SLUG, 'Caixa tampa e fundo (cantos colados)', 'Lid and base box (glued corners)', 'Tampa encaixada', 'tampa e fundo / ECMA B (bandeja colada)',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Cartao duplex/triplex 300 a 400 g', {'tampa': tampa},
                   ['Vincar todas as linhas azuis das duas pecas.',
                    'FUNDO: levantar as 4 paredes; passar cola nas 4 abas e grudar cada uma por dentro da parede esquerda/direita.',
                    'TAMPA: montar do mesmo jeito (ela e um pouco maior para vestir o fundo).',
                    'Colocar o produto no fundo e vestir a tampa.'])
    f = Piece('fundo', 'Fundo', 'Base')
    bandeja(f, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    tp = Piece('tampa', 'Tampa', 'Lid')
    Ct = C + 4 * t + folga; Lt = L + 2 * t + folga
    bandeja(tp, Ct, Lt, At, t, up_paredes=(0, 0, 1), nome_base=('Tampa (topo)', 'Lid top'), principal=True, por_baixo=False)
    tp.checks += [('vao da tampa no comprimento = fundo por fora (C + 4t) + folga', Ct, C + 4 * t + folga, 0.01),
                  ('vao da tampa na largura = fundo por fora (L + 2t) + folga', Lt, L + 2 * t + folga, 0.01)]
    # (revisao geral 26/11, banca de arte) a tampa cobre a parte de cima das paredes do fundo: arte so na faixa visivel (igual a E0018)
    Hw = R(A + t / 2); Bx = R(C + 3 * t); By = R(L + t)
    vis = R(Hw - R(At + t / 2 + t))
    paredes = {'PF': (lambda h: rect(t, -h, Bx - t, 0)), 'PV': (lambda h: rect(t, By, Bx - t, By + h)),
               'PE': (lambda h: rect(-h, 0, 0, By)), 'PD': (lambda h: rect(Bx, 0, Bx + h, By))}
    novas = []
    for a in f.art:
        k = a['panel']
        if k not in paredes:
            novas.append(a); continue
        coberta = {'PF': rect(t, -Hw, Bx - t, -max(vis, 0)), 'PV': rect(t, By + max(vis, 0), Bx - t, By + Hw),
                   'PE': rect(-Hw, 0, -max(vis, 0), By), 'PD': rect(Bx + max(vis, 0), 0, Bx + Hw, By)}[k]
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            continue
        f.no_art.append({'poly': coberta, 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
        a['visivel'] = paredes[k](vis)
        a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
