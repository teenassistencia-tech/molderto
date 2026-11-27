# -*- coding: utf-8 -*-
"""E0018 - Caixa de papelao tampa e fundo (telescopica, FEFCO 0301): 2 bandejas de cantos colados/grampeados,
a tampa veste o fundo por fora. Onda B t = 3 mm (ou E 1,5 mm para presente). C x L x A = interna do FUNDO.
Uso: python E0018_caixa_papelao_tampa_fundo_0301.py C L A [t] [--var tampa=auto|total|altura_em_mm]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0018', 'caixa_papelao_tampa_fundo_0301'
SIZES = [(200, 150, 80), (300, 220, 100), (400, 300, 150)]


def build(C, L, A, t=3.0, tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 100 and L >= 80 and A >= 40, 'minimos: C 100, L 80, A 40 mm'
    At = R(max(40, round(0.5 * A))) if tampa == 'auto' else (A if tampa == 'total' else float(tampa))
    At = min(At, A)
    folga = R(round(max(2.0, 1.3 * t) * 2) / 2)  # (rodada 4) folga total ~4 mm na onda B (bojos de canto + tolerancia de vinco do ondulado)
    g = R(max(25, min(45, 0.35 * A + 10)))   # abas de canto de ondulado (grampo ou cola)
    st = Structure(CODE, SLUG, 'Caixa de papelao tampa e fundo (telescopica)', 'Telescope box, lid and base (corrugated)', 'Papelao ondulado',
                   'FEFCO 0301 (tampa parcial) / 0301 tampa total',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Papelao ondulado onda B (3 mm); presente fino: onda E (1,5 mm)', {'tampa': tampa},
                   ['Vincar todas as linhas azuis das duas pecas (vinco de ondulado). Onda paralela a L (fica em pe nas paredes Frente/Verso, as que mais carregam).',
                    'FUNDO: levantar as 4 paredes; colar (PVA/hot-melt) ou grampear as 4 abas de canto por DENTRO das paredes esquerda/direita.',
                    'TAMPA: montar do mesmo jeito (ela e maior para vestir o fundo por fora).',
                    'Colocar o produto no fundo e vestir a tampa.' + (' Com tampa total, ela fica ~%g mm acima da mesa (normal).' % t if tampa == 'total' else ''),
                    'Formato: so corta em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; nao em plotter de vinil.'])
    f = Piece('fundo', 'Fundo', 'Base')
    bandeja(f, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=g)
    tp = Piece('tampa', 'Tampa', 'Lid')
    Ct = R(C + 4 * t + folga); Lt = R(L + 2 * t + folga)
    bandeja(tp, Ct, Lt, At, t, up_paredes=(0, 0, 1), nome_base=('Tampa (topo)', 'Lid top'), principal=True, por_baixo=False, g_aba=g)
    tp.checks += [('vao da tampa no comprimento = fundo por fora (C + 4t) + folga', Ct, C + 4 * t + folga, 0.01),
                  ('vao da tampa na largura = fundo por fora (L + 2t) + folga', Lt, L + 2 * t + folga, 0.01)]
    # (rodada 4, banca de arte) a tampa cobre a parte de cima das paredes do fundo: arte so na faixa visivel
    Hw = R(A + t / 2); Bx = R(C + 3 * t); By = R(L + t)
    cob = R(At + t / 2 + t)                 # parede da tampa + espessura do topo da tampa
    vis = R(Hw - cob)
    paredes = {'PF': (lambda h: rect(t, -h, Bx - t, 0)), 'PV': (lambda h: rect(t, By, Bx - t, By + h)),
               'PE': (lambda h: rect(-h, 0, 0, By)), 'PD': (lambda h: rect(Bx, 0, Bx + h, By))}
    novas = []
    for a in f.art:
        k = a['panel']
        if k not in paredes:
            novas.append(a); continue
        coberta = {'PF': rect(t, -Hw, Bx - t, -max(vis, 0)), 'PV': rect(t, By + max(vis, 0), Bx - t, By + Hw),
                   'PE': rect(-Hw, 0, -max(vis, 0), By), 'PD': rect(Bx + max(vis, 0), 0, Bx + Hw, By)}[k]
        if vis < 12:                         # faixa visivel pequena demais: parede inteira sem arte (tampa total)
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
