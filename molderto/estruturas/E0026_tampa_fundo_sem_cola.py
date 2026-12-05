# -*- coding: utf-8 -*-
"""E0026 - Caixa tampa e fundo SEM COLA (2 bandejas de laterais duplas, FEFCO 0422 + tampa 0422 que veste o fundo).
Fundo e tampa: laterais roladas presas por orelhas e linguetas nas fendas (nenhuma gota de cola).
C x L x A = medida interna do FUNDO. Micro-ondulado E (t 1,5) ou cartao 450 g (t 0,6).
(05/12 01h17) visor=nao|retangular|redondo: janela no TOPO da tampa (filme colado por dentro, longe das laterais roladas e das fendas);
faixa da logo junto da FRENTE da tampa (mesma regra das E0007/E0008/E0010).
Uso: python E0026_tampa_fundo_sem_cola.py C L A [t] [--var tampa=auto|total|altura_em_mm] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, rect, cli
from molderto_ondulado import caixa_parede_dupla
from molderto_pecas import recorte_meia_lua

CODE, SLUG = 'E0026', 'tampa_fundo_sem_cola'
SIZES = [(150, 150, 60), (250, 180, 80), (350, 250, 100)]


def _cotas(pc, i):
    Bx, By, H, Hi, wE = i['Bx'], i['By'], i['H'], i['Hi'], i['wE']
    pc.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H - wE, -H, '%g' % wE), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx),
                  (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + wE, '%g' % wE), (Bx + H + wE, Bx + H + wE + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + H, '%g' % H)]


def build(C, L, A, t=1.5, tampa='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    assert C >= 60 and L >= 50 and A >= 25, 'minimos: C 60, L 50, A 25 mm'
    assert L >= 0.9 * A, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    folga = 1.0 if t < 1 else 2.0                  # folga total entre fundo (por fora) e tampa (por dentro)
    Hf = R(A + t + 0.5)                            # parede externa do fundo
    if tampa == 'auto':
        At = R(max(20, round(0.45 * A)))
    elif tampa == 'total':
        At = R(Hf + t)                             # tampa total: a parede da tampa chega na mesa
    else:
        At = float(tampa)
    At = min(At, R(Hf + t)); At = max(At, 20.0)
    st = Structure(CODE, SLUG, 'Caixa tampa e fundo sem cola (laterais duplas)', 'Glueless lid and base box (double side walls)', 'Tampa encaixada',
                   'FEFCO 0422 (fundo) + tampa 0422 telescopica, sem cola',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)', dict({'tampa': tampa}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar todas as linhas azuis das duas pecas; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla. Onda paralela aos vincos das laterais.',
                    'FUNDO: levantar Frente e Verso, dobrar as 4 orelhas para dentro (encostam nas laterais).',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'TAMPA: montar do mesmo jeito (ela e maior e mais baixa). Nenhuma cola.',
                    'Colocar o produto no fundo e vestir a tampa (a borda dobrada da tampa fica para baixo; frente com frente).'])
    # ---------------- Fundo
    f = Piece('fundo', 'Fundo', 'Base')
    i = caixa_parede_dupla(f, C, L, A, t, rolar=('E', 'D'), tampa=False, folga=0.5)
    _cotas(f, i)
    Bx, By, H = i['Bx'], i['By'], i['H']
    f.panels['B'].pt = 'Fundo (por baixo)'
    for a in f.art: a['principal'] = False      # a logo principal fica no topo da tampa
    # ---------------- Tampa (vista de cima: esquerda/direita da faca = da caixa)
    Ct = R(Bx + t + folga); Lt = R(By + t + folga)   # fundo por fora (vinco a vinco + t) + folga
    tp = Piece('tampa', 'Tampa', 'Lid')
    j = caixa_parede_dupla(tp, Ct, Lt, At, t, rolar=('E', 'D'), tampa=False, folga=0.5)
    _cotas(tp, j)
    ren = {'B': ('Tampa (topo)', 'Lid top'), 'PE': ('Lateral esquerda', 'Left side'), 'PD': ('Lateral direita', 'Right side'),
           'PEI': ('Lateral esquerda interna', 'Inner left side'), 'PDI': ('Lateral direita interna', 'Inner right side'),
           'SE': ('Borda da lateral esquerda', 'Left side rim'), 'SD': ('Borda da lateral direita', 'Right side rim')}
    for k, (a, b) in ren.items():
        tp.panels[k].pt, tp.panels[k].en = a, b
    tp.art = [{'panel': 'B', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa; texto de pe para quem olha a caixa de frente. ATENCAO: 4 fendas de trava cortam a borda esquerda/direita do topo (a ponta das linguetas aparece ali); a area segura ja desconta.'}]
    if tampa == 'total':    # (banca r6: vinco + corte) tampa total vira pistao e chega na mesa: meia-lua de dedo na Frente e no Verso da tampa
        Hl = j['H']; r = R(min(15, max(12, 0.12 * j['Bx']), 0.45 * Hl))
        for k, yb in (('PF', -Hl), ('PV', j['By'] + Hl)):
            p_ = tp.panels[k]; p_.cover = p_.pts
            p_.pts = recorte_meia_lua(p_.pts, j['Bx'] / 2, yb, r, 2.0)
            tp.no_art.append({'poly': [(round(j['Bx'] / 2 + (r + 1) * __import__('math').cos(a / 20 * 3.14159), 4), round(yb + (r + 1) * __import__('math').sin(a / 20 * 3.14159) * (1 if k == 'PF' else -1), 4)) for a in range(21)], 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
    for k in ('PF', 'PV', 'PE', 'PD'):
        tp.art.append({'panel': k, 'up3d': (0, 0, 1), 'nota': 'parede da tampa; o topo da tampa fica para cima'})
    tp.so_cor += ['PEI', 'PDI']   # (banca r6: arte) interior da tampa: so cor (frente/verso/topo internos sao o verso do papel)
    tp.checks += [('vao interno da tampa no comprimento = fundo por fora (Bx + t) + folga', j['Bx'] - 6 * t - 1.0, Bx + t + folga, 0.01),
                  ('vao interno da tampa na largura = fundo por fora (By + t) + folga', j['By'] - 2 * t - 1.0, By + t + folga, 0.01)]
    # ---------------- arte do fundo: a tampa cobre a parte de cima das paredes
    cob = R(j['H'] + t)                    # parede externa da tampa + espessura do topo
    vis = R(H - cob)
    xl, xr = R(t), R(Bx - t)
    paredes = {'PF': (lambda a, b: rect(xl, -b, xr, -a)), 'PV': (lambda a, b: rect(xl, By + a, xr, By + b)),
               'PE': (lambda a, b: rect(-b, 0, -a, By)), 'PD': (lambda a, b: rect(Bx + a, 0, Bx + b, By))}
    novas = []
    for a in f.art:
        k = a['panel']
        if k not in paredes:
            novas.append(a); continue
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede externa do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            continue
        f.no_art.append({'poly': paredes[k](max(vis, 0), H), 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
        a['visivel'] = paredes[k](0, vis)
        a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    if visor != 'nao':
        _visor(tp, j, t, st, visor, folga)
    st.pieces += [tp, f]
    return st


def _visor(pc, j, t, st, visor, folga):
    """(05/12 01h17) Janela no topo da tampa (painel B da peca tampa). Leitura: FRENTE da tampa = y 0 (embaixo), Verso = y By.
    Por dentro do topo ficam, junto das bordas esquerda/direita, a lateral interna rolada (face a ~wE + t do vinco) e a 1 mm
    a ponta das fendas; Frente e Verso sao de camada simples. Filme = janela + 8 mm por lado, colado por DENTRO do topo:
    >= 4 + t da face da lateral interna e dos vincos da Frente/Verso. Pontes laterais >= 15 (25 se tampa > 200), janela <= 45% em tampa grande."""
    from shapely.geometry import Polygon
    Bx, By, wE = j['Bx'], j['By'], j['wE']
    tt = t if t >= 1 else 0.0
    grande = max(Bx, By) > 200
    xin = R(wE + t)                                   # face da lateral interna rolada, medida do vinco (x = 0 / x = Bx)
    # (banca vinco r1) a borda das paredes do fundo apoia por dentro do topo da tampa: de (3t+0,5) ate (3t+0,5) + folga + (3,5t+0,5)
    # com o fundo deslocado ao maximo -> filme >= 2 mm alem dela (a borda nao calca nem raspa o filme)
    xbf = R((3 * t + 0.5) + folga + (3.5 * t + 0.5))
    Mx = R(max(xin + 4.0 + t + 8.0, xbf + 2.0 + 8.0, 15.0 + tt, 25.0 if grande else 0.0))
    Mb = R(max(4.0 + t + 8.0, 20.0 + tt if grande else 15.0 + tt))
    ya0 = R(6.0 + tt)                                 # faixa da logo comeca 6 mm (+t) do vinco da Frente
    fl = R(max(20.0, 0.22 * By))
    ya1 = R(ya0 + fl)
    y0w = R(ya1 + 4.0); y1w = R(By - Mb)
    lim45 = grande or t >= 1                          # (banca vinco r1) ondulado: janela <= 45% do topo sempre
    if lim45 and visor == 'retangular':
        while (Bx - 2 * Mx) * (y1w - y0w) > 0.45 * Bx * By: Mx = R(Mx + 0.5)
    Mb2 = R(max(Mb, (Bx - 2 * Mx) / 10.0))            # (banca vinco r1) tira do Verso em vao longo: >= largura da janela / 10
    if Mb2 > Mb:
        Mb = Mb2; y1w = R(By - Mb)
    xw0, xw1 = Mx, R(Bx - Mx)
    assert xw1 - xw0 >= 30 and y1w - y0w >= 20, 'tampa pequena demais para janela + faixa da logo (use visor=nao)'
    if visor == 'redondo':
        rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Bx / 2); cy = R((y0w + y1w) / 2)
        nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.009 / rr)))); nseg += (-nseg) % 4
        win = [(R(cx + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
    else:
        rc = 4.0 if t >= 1 else 3.0
        win = []
        for cx_, cy_, a0 in ((xw0 + rc, y0w + rc, 180), (xw1 - rc, y0w + rc, 270), (xw1 - rc, y1w - rc, 0), (xw0 + rc, y1w - rc, 90)):
            win += [(R(cx_ + rc * math.cos(math.radians(a0 + 7.5 * k))), R(cy_ + rc * math.sin(math.radians(a0 + 7.5 * k)))) for k in range(13)]
        win = [(R(Bx / 2), y1w)] + win[39:] + win[:39]   # (banca corte r1) caminho comeca no MEIO do lado reto do Verso (emenda da lamina em trecho reto)
    gw = Polygon(win)
    pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
    pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido', 'sangria_entra': True})
    pc.panels['B'].label_dy = R((ya0 + ya1) / 2 - 6.0 - By / 2)
    filme = gw.envelope.buffer(8.0, join_style=2)
    gx0, gy0, gx1, gy1 = gw.bounds
    fx0, fy0, fx1, fy1 = filme.bounds
    topo = Polygon(pc.panels['B'].pts)
    dlat = min(fx0 - xin, (Bx - xin) - fx1)
    dbf = min(fx0 - xbf, (Bx - xbf) - fx1)
    dfr = fy0; dvs = By - fy1
    pl = min(gx0, Bx - gx1); pv = By - gy1
    pc.checks += [('filme do visor dentro do topo da tampa', topo.contains(filme), True, 0),
                  ('filme a >= 4 + t da lateral interna rolada (medido %.2f mm)' % dlat, bool(dlat >= 4.0 + t - 0.01), True, 0),
                  ('filme a >= 4 + t dos vincos da Frente/Verso (medido %.2f / %.2f mm)' % (dfr, dvs), bool(min(dfr, dvs) >= 4.0 + t - 0.01), True, 0),
                  ('filme a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % dbf, bool(dbf >= 2.0 - 0.01), True, 0),
                  ('ponte lateral da janela >= %g mm (medido %.2f)' % (25 if grande else 15, pl), bool(pl >= (25.0 if grande else 15.0) - 0.01), True, 0),
                  ('ponte do Verso >= %g mm (medido %.2f)' % (Mb, pv), bool(pv >= Mb - 0.01), True, 0),
                  ('janela <= 45%% do topo (ondulado ou tampa grande) (%.0f%%)' % (100 * gw.area / (Bx * By)), bool((not lim45) or gw.area <= 0.45 * Bx * By + 1), True, 0),
                  ('tira do Verso >= largura da janela / 10', bool(pv >= (gx1 - gx0) / 10.0 - 0.01), True, 0),
                  ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0),
                  ('janela nao encosta na faixa da logo', bool(gy0 >= ya1 + 4.0 - 0.01), True, 0)]
    al = rect(R(max(Mx - 8.0, xin + 3.0)), ya0, R(min(Bx - Mx + 8.0, Bx - xin - 3.0)), ya1)
    for a_ in pc.art:
        if a_['panel'] == 'B':
            a_['area_logo'] = al
            a_['nota'] = ('topo da tampa: logo/nome na faixa da FRENTE (area_logo), o produto aparece pela janela atras dela. A cor de fundo entra 3 mm '
                          'no recorte da janela (sangria, sem fio branco; o visor e proibido para CONTEUDO). As pontas das linguetas aparecem nas fendas das bordas esquerda/direita. '
                          'Evite texto fino entre 3 e 8 mm em volta da janela (a borda do filme por dentro pode marcar no cartao).'
                          + (' Faixa da logo curta (%.0f mm): prefira logo sem texto longo.' % (ya1 - ya0) if ya1 - ya0 < 25 else ''))
    st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus).')
    st.montagem.insert(2, 'Visor: ANTES de armar a tampa, colar o filme (acetato/PET 0,2 a 0,25 mm, %.1f x %.1f mm = janela + 8 mm de cada lado, cantos chanfrados 2 mm) '
                          'por DENTRO do topo da tampa (lado sem impressao), centrado na janela (tolerancia +-1 mm), cola so na sobra (de preferencia fita dupla face <= 0,15 mm; hot-melt so em filete <= 0,5 mm '
                          'dentro da sobra de 8 mm, para a borda do fundo nao calcar; no micro-ondulado a cola PVA demora a pegar). O filme nao chega nas laterais roladas nem nos vincos: a tampa continua armando sem cola.' % (gx1 - gx0 + 16, gy1 - gy0 + 16))
    st.params['visor_mm'] = '%.1f x %.1f' % (gx1 - gx0, gy1 - gy0)
    st.params['filme_visor_mm'] = '%.1f x %.1f' % (gx1 - gx0 + 16, gy1 - gy0 + 16)
    st.material = st.material + ' + filme PET/acetato 0,2 a 0,25 mm (visor)'


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
