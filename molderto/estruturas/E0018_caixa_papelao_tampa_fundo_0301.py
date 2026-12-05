# -*- coding: utf-8 -*-
"""E0018 - Caixa de papelao tampa e fundo (telescopica, FEFCO 0301): 2 bandejas de cantos colados/grampeados,
a tampa veste o fundo por fora. Onda B t = 3 mm (ou E 1,5 mm para presente). C x L x A = interna do FUNDO.
(05/12 05h17) visor=nao|retangular|redondo: janela no TOPO da tampa (filme colado por dentro, alem da borda das paredes do fundo);
faixa da logo junto da FRENTE da tampa (mesma regra das E0007/E0008/E0010/E0026).
Uso: python E0018_caixa_papelao_tampa_fundo_0301.py C L A [t] [--var tampa=auto|total|altura_em_mm] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0018', 'caixa_papelao_tampa_fundo_0301'
SIZES = [(200, 150, 80), (300, 220, 100), (400, 300, 150)]


def build(C, L, A, t=3.0, tampa='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    assert C >= 100 and L >= 80 and A >= 40, 'minimos: C 100, L 80, A 40 mm'
    At = R(max(40, round(0.5 * A))) if tampa == 'auto' else (A if tampa == 'total' else float(tampa))
    At = min(At, A)
    folga = R(round(max(2.0, 1.3 * t) * 2) / 2)  # (rodada 4) folga total ~4 mm na onda B (bojos de canto + tolerancia de vinco do ondulado)
    g = R(max(25, min(45, 0.35 * A + 10)))   # abas de canto de ondulado (grampo ou cola)
    st = Structure(CODE, SLUG, 'Caixa de papelao tampa e fundo (telescopica)', 'Telescope box, lid and base (corrugated)', 'Papelao ondulado',
                   'FEFCO 0301 (tampa parcial) / 0301 tampa total',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Papelao ondulado onda B (3 mm); presente fino: onda E (1,5 mm)', dict({'tampa': tampa}, **({'visor': visor} if visor != 'nao' else {})),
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
    if visor != 'nao':
        _visor(tp, R(Ct + 3 * t), R(Lt + t), t, st, visor, folga)
    st.pieces += [tp, f]
    return st


def _visor(pc, Bx, By, t, st, visor, folga):
    """(05/12 05h17) Janela no topo da tampa (painel B da peca tampa; base rect(0,0,Bx,By), FRENTE = y 0).
    Por dentro do topo: nas bordas esquerda/direita ficam parede da tampa + aba de canto colada (2t) e, encostada nelas,
    a borda das paredes do fundo + abas de canto (2t), deslocada ate 'folga'; na Frente/Verso: parede (t) + parede do fundo (t).
    Filme = janela + 8 mm por lado, colado por DENTRO do topo, >= 2 mm alem dessa borda com o fundo deslocado ao maximo."""
    from shapely.geometry import Polygon
    tt = t if t >= 1 else 0.0
    grande = max(Bx, By) > 200
    xbf = R(2 * t + folga + 2 * t + t)                # fim da borda do fundo (parede + aba) medido do vinco lateral, com folga toda de um lado
    ybf = R(t + folga + t + t)                        # idem na Frente/Verso (sem aba de canto)
    Mx = R(max(xbf + 3.0 + 8.0, 15.0 + tt, 25.0 if grande else 0.0))
    Mb = R(max(ybf + 3.0 + 8.0, 20.0 + tt if grande else 15.0 + tt))
    ya0 = R(6.0 + tt)                                 # faixa da logo comeca 6 mm (+t) do vinco da Frente
    fl = R(max(20.0, 0.22 * By))
    ya1 = R(ya0 + fl)
    y1w = R(By - Mb)
    y0w = R(max(ya1 + 8.0, ybf + 3.0 + 8.0))   # (banca arte r1) faixa da logo termina 8 mm antes da janela (fora da marca da borda do filme)
    lim45 = grande or t >= 1                          # ondulado: janela <= 45% do topo sempre (regra da E0026)
    if lim45 and visor == 'retangular':
        while (Bx - 2 * Mx) * (y1w - y0w) > 0.45 * Bx * By: Mx = R(Mx + 0.5)
    Mb2 = R(max(Mb, (Bx - 2 * Mx) / 10.0))            # tira do Verso em vao longo: >= largura da janela / 10
    if Mb2 > Mb:
        Mb = Mb2; y1w = R(By - Mb)
    xw0, xw1 = Mx, R(Bx - Mx)
    assert xw1 - xw0 >= 30 and y1w - y0w >= 20, 'tampa pequena demais para janela + faixa da logo (use visor=nao)'
    if visor == 'redondo':
        rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Bx / 2); cy = R((y0w + y1w) / 2)
        nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.008 / rr)))); nseg += (-nseg) % 4
        win = [(R(cx + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
    else:
        rc = 4.0 if t >= 1 else 3.0
        win = []
        for cx_, cy_, a0 in ((xw0 + rc, y0w + rc, 180), (xw1 - rc, y0w + rc, 270), (xw1 - rc, y1w - rc, 0), (xw0 + rc, y1w - rc, 90)):
            win += [(R(cx_ + rc * math.cos(math.radians(a0 + 7.5 * k))), R(cy_ + rc * math.sin(math.radians(a0 + 7.5 * k)))) for k in range(13)]
        win = [(R(Bx / 2), y1w)] + win[39:] + win[:39]   # caminho comeca no MEIO do lado reto do Verso (emenda da lamina em trecho reto)
    gw = Polygon(win)
    pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
    pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido', 'sangria_entra': True})
    pc.panels['B'].label_dy = R((ya0 + ya1) / 2 - 6.0 - By / 2)
    filme = gw.envelope.buffer(8.0, join_style=2)
    gx0, gy0, gx1, gy1 = gw.bounds
    fx0, fy0, fx1, fy1 = filme.bounds
    topo = Polygon(pc.panels['B'].pts)
    dbx = min(fx0 - xbf, (Bx - xbf) - fx1)
    dby = min(fy0 - ybf, (By - ybf) - fy1)
    pl = min(gx0, Bx - gx1); pv = By - gy1
    pc.checks += [('filme do visor dentro do topo da tampa', topo.contains(filme), True, 0),
                  ('filme a >= 3 mm da borda do fundo deslocado ao maximo nas laterais (medido %.2f mm)' % dbx, bool(dbx >= 3.0 - 0.01), True, 0),
                  ('filme a >= 3 mm da borda do fundo deslocado ao maximo na Frente/Verso (medido %.2f mm)' % dby, bool(dby >= 3.0 - 0.01), True, 0),
                  ('ponte lateral da janela >= %g mm (medido %.2f)' % (25 if grande else 15, pl), bool(pl >= (25.0 if grande else 15.0) - 0.01), True, 0),
                  ('ponte do Verso >= %g mm (medido %.2f)' % (Mb, pv), bool(pv >= Mb - 0.01), True, 0),
                  ('janela <= 45%% do topo (ondulado ou tampa grande) (%.0f%%)' % (100 * gw.area / (Bx * By)), bool((not lim45) or gw.area <= 0.45 * Bx * By + 1), True, 0),
                  ('tira do Verso >= largura da janela / 10', bool(pv >= (gx1 - gx0) / 10.0 - 0.01), True, 0),
                  ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0),
                  ('faixa da logo termina >= 8 mm antes da janela', bool(gy0 >= ya1 + 8.0 - 0.01), True, 0)]
    al = rect(R(max(Mx - 8.0, xbf + 3.0)), ya0, R(min(Bx - Mx + 8.0, Bx - xbf - 3.0)), ya1)
    for a_ in pc.art:
        if a_['panel'] == 'B':
            a_['area_logo'] = al
            a_['nota'] = ('topo da tampa: logo/nome na faixa da FRENTE (area_logo), o produto aparece pela janela atras dela. A cor de fundo entra 3 mm '
                          'no recorte da janela (sangria, sem fio branco; o visor e proibido para CONTEUDO). '
                          'Evite texto fino entre 3 e 8 mm em volta da janela (a borda do filme por dentro pode marcar no papelao).'
                          + (' Faixa da logo curta (%.0f mm): prefira logo sem texto longo.' % (ya1 - ya0) if ya1 - ya0 < 25 else ''))
    st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus). '
                          'Borracha de expulsao a <= 3 mm da lamina do visor; no ondulado prefira lamina de bisel central. Na mesa plana: cortar o visor ANTES do contorno da tampa. No ondulado a borda da janela mostra a onda: se quiser acabamento fino, use onda E (t 1,5).')
    esp = '0,3' if max(gx1 - gx0, gy1 - gy0) > 250 else '0,25 a 0,3'
    st.montagem.insert(2, 'Visor: ANTES de armar a tampa, colar o filme (acetato/PET %s mm, %.1f x %.1f mm = janela + 8 mm de cada lado, cantos chanfrados 2 mm) '
                          'por DENTRO do topo da tampa (lado sem impressao), centrado na janela (tolerancia +-1 mm), com FITA DUPLA FACE <= 0,15 mm continua nos 4 lados da sobra '
                          '(hot-melt so como alternativa, filete <= 0,5 mm no meio da sobra: marca a capa e franze o filme; PVA demora a pegar no ondulado). '
                          'O filme fica >= 3 mm longe da borda das paredes do fundo e das abas de canto da tampa.' % (esp, gx1 - gx0 + 16, gy1 - gy0 + 16))
    st.params['visor_mm'] = '%.1f x %.1f' % (gx1 - gx0, gy1 - gy0)
    st.params['filme_visor_mm'] = '%.1f x %.1f' % (gx1 - gx0 + 16, gy1 - gy0 + 16)
    st.material = st.material + ' + filme PET/acetato %s mm (visor)' % esp


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
