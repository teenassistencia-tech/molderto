# -*- coding: utf-8 -*-
"""E0007 - Caixa tampa e fundo (2 pecas, cantos colados / lid and base). Cartao.
C x L x A = medida interna do FUNDO. A tampa veste o fundo por fora com 0,5 mm de folga por lado (0,75 se C > 200).
Uso: python E0007_tampa_e_fundo.py C L A [t] [--var tampa=altura_em_mm|total] [--var visor=nao|retangular|redondo]"""
from molderto import Structure, Piece, R, rect, cli, rrect, circle
from molderto_pecas import bandeja

CODE, SLUG = 'E0007', 'tampa_e_fundo'
SIZES = [(100, 100, 40), (150, 100, 50), (220, 160, 60)]


def build(C, L, A, t=0.4, tampa='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 30 and A >= 15, 'minimos: C 40, L 30, A 15 mm'
    assert visor in ('nao', 'retangular', 'redondo')
    At = R(max(15, round(0.5 * A))) if tampa == 'auto' else (A if tampa == 'total' else float(tampa))
    folga = 1.0 if C <= 200 else 1.5        # folga total (0,5 mm por lado; 0,75 em caixa grande para nao fazer efeito pistao)
    st = Structure(CODE, SLUG, 'Caixa tampa e fundo (cantos colados)', 'Lid and base box (glued corners)', 'Tampa encaixada', 'tampa e fundo / ECMA B (bandeja colada)',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Cartao duplex/triplex 300 a 400 g', {'tampa': tampa, 'visor': visor},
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
    if visor != 'nao':
        # (28/11 19h17) janela no TOPO da tampa (mesma regra da E0061): faixa da logo junto da frente, visor nunca come a logo
        b = tp.panels['B'].poly.bounds
        bx, by = b[2] - b[0], b[3] - b[1]
        # (05/12 02h17, regra 'borda do fundo x filme' da E0026) a borda das paredes do fundo (parede + aba colada = 2t) encosta por dentro do topo
        # de 1,5t (parede + aba da tampa) ate 1,5t + folga + 2t com o fundo deslocado ao maximo -> filme (janela + 6) >= 2 mm alem dela
        borda = 3.5 * t + folga
        m = R(max(10.0, 0.12 * min(bx, by), 6.0 + 2.0 + borda))
        band = R(max(20.0, 0.30 * by))
        x0, x1, y0, y1 = b[0] + m, b[2] - m, b[1] + band + 3.0, b[3] - m
        assert x1 - x0 >= 30 and y1 - y0 >= 25, 'visor: tampa pequena demais (janela %.0f x %.0f; minimo 30 x 25 mm)' % (x1 - x0, y1 - y0)
        if visor == 'redondo':
            r = min(x1 - x0, y1 - y0) / 2
            pts = circle((x0 + x1) / 2, (y0 + y1) / 2, r, 72); jan = (R(2 * r), R(2 * r))
        else:
            pts = rrect(x0, y0, x1, y1, 4.0); jan = (R(x1 - x0), R(y1 - y0))
        tp.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        dbf = R(m - 6.0 - borda)
        tp.checks.append(('visor: filme (janela + 6) a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % dbf, 1.0 if dbf >= 1.99 else 0.0, 1.0, 0.01))
        tp.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        for a in tp.art:
            if a['panel'] == 'B':
                a['area_logo'] = [(R(b[0] + 6), R(b[1] + 3)), (R(b[2] - 6), R(b[1] + 3)), (R(b[2] - 6), R(b[1] + band)), (R(b[0] + 6), R(b[1] + band))]
                a['nota'] = 'topo da tampa: logo na faixa da frente (abaixo da janela)'
        st.params['janela_mm'] = list(jan)
        if max(C, L) >= 140:   # janela grande: moldura cede ao pegar pelo meio
            st.material = 'Cartao duplex/triplex 350 g (janela grande na tampa) + acetato PET 0,2 mm'
        else:
            st.material = 'Cartao duplex/triplex 300 a 400 g + acetato PET 0,2 mm'
        st.montagem = ['VISOR: antes de montar a tampa, colar acetato (PET 0,2 mm) por dentro da janela, 6 mm maior que a janela em volta (fita dupla face fina ou cola de acetato; nao pode chegar nos vincos).'] + st.montagem
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
