# -*- coding: utf-8 -*-
"""E0069 - Caixa maleta com alca (handle box / briefcase box, topo reto). Cartao.
Corpo colado de 4 paredes; Frente e Verso continuam em meia-tampa horizontal (cada uma cobre metade da profundidade)
e em alca vertical com furo. As 2 alcas encostam costas com costas no meio do topo e travam com a lingueta do Verso
enfiada na fenda da Frente (sem cola, reabre). As laterais levam abas de po que deitam por baixo das meias-tampas.
Fundo: encaixado (tampa + lingueta), automatico (crash lock) ou 1-2-3 (snap lock sem cola, igual E0004). Base: geometria do fundo/alca da E0038 (aprovada).
C x L x A = medida interna do corpo (A = altura interna ate as meias-tampas).
Uso: python E0069_caixa_maleta_alca.py C L A [t] [--var fundo=encaixado|automatico|123] [--var visor=nao|retangular]"""
import math
from molderto import Structure, Piece, R, rect, fillet, rrect, cli
from molderto_pecas import cola_recuada, fecho_tampa, H1, SH

CODE, SLUG = 'E0069', 'caixa_maleta_alca'
SIZES = [(90, 45, 70), (150, 60, 110), (220, 80, 160)]


def build(C, L, A, t=0.4, fundo='encaixado', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fundo in ('encaixado', 'automatico', '123') and visor in ('nao', 'retangular')
    assert 60 <= C <= 300 and 30 <= L <= 140 and L <= C and A >= 40, 'C 60 a 300; L 30 a 140 (L <= C); A >= 40'
    Wc = R(C + t); Wl = R(L + t)
    Hc = R(max(42, min(60, 0.3 * C + 12)))                               # altura da alca acima do topo
    wh = R(min(90, 0.62 * Wc))                                           # furo da alca (oval)
    assert Wc - wh >= 20, 'C pequeno demais para o furo da alca'
    auto = fundo == 'automatico'
    st = Structure(CODE, SLUG, 'Caixa maleta com alca (topo reto)', 'Briefcase handle box (flat top)', 'Formatos especiais',
                   'caixa maleta / handle box: meias-tampas + alca travada, fundo %s' % {'encaixado': 'encaixado (ECMA A20)', 'automatico': 'automatico (ECMA A60)', '123': '1-2-3 / snap lock (familia ECMA A60)'}[fundo],
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {'fundo': fundo, 'visor': visor},
                   ['Fibra do cartao na horizontal (ao longo de C). Vincar todas as linhas azuis.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Lateral direita.' + (' Fundo automatico: ver passo 3.' if auto else ''),
                    {'encaixado': 'Fundo: abas de po para dentro, tampa do fundo e lingueta por dentro da Frente.',
                     'automatico': 'Fundo automatico: antes de fechar o corpo, voltar as abinhas de cola pelas diagonais e colar no verso (tracejado verde); colar o corpo achatado. Ao abrir, o fundo arma sozinho.',
                     '123': 'Fundo 1-2-3: (1) dobrar para dentro a aba grande do Verso (a que tem a boca); (2) as 2 abas laterais por cima; (3) a aba da Frente, empurrando a lingua pela boca ate as orelhas passarem e travarem por dentro.'}[fundo],
                    'Colocar o produto.',
                    'Topo: pre-dobrar as 2 alcas para tras (vinco reverso). Dobrar para dentro as 2 abas de po das laterais. Baixar as 2 meias-tampas (Frente e Verso) por cima delas: as alcas sobem juntas no meio.',
                    'Encostar as 2 alcas costas com costas, dobrar a lingueta do Verso por cima da alca da Frente e enfiar a ponta na fenda. Os furos ficam alinhados para segurar.',
                    {'encaixado': 'Carga: fundo encaixado ate ~0,5 kg; para produto mais pesado use fundo automatico.',
                     'automatico': 'Carga: fundo automatico ate ~1 kg em triplex 350 g (testar amostra para C >= 200).',
                     '123': 'Carga: fundo 1-2-3 sem cola ate ~%s kg em cartao 350 g (trava pela lingua do Fundo 3; o Fundo 2 so fecha os cantos); produto pesado: fundo automatico.' % ('0,5' if C >= 200 else '0,5 a 0,8')}[fundo]])
    pc = Piece('caixa', 'Caixa', 'Box')
    x = [0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
    assert not auto or A >= 0.75 * L + 10, 'fundo automatico: A >= 0,75 L + 10'
    if fundo == '123':                   # igual E0004: 2 camadas no fundo + aba de po em cima + 1t de folga
        Hh = R(A + 4 * t)
        bot = {'V': R(2 * t), 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    else:
        Hh = R(A + 3 * t)
        bot = {'V': R(t), 'F': R(t), 'LE': 0.0, 'LD': 0.0} if auto else {'V': 0.0, 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    Hs = R(Hh - t)                       # laterais 1t abaixo do vinco das meias-tampas (as abas de po ficam por baixo)
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    ids = ['V', 'LE', 'F', 'LD']
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        top_k = Hh if k in ('V', 'F') else Hs
        pts = rect(x[i], bot[k], x[i + 1], top_k)
        ax = None
        if i:
            ax = [(x[i], max(bot[k], bot[par])), (x[i], min(Hh if par in ('V', 'F') else Hs, top_k))]
        pc.add(k, nm[k][0], nm[k][1], 'face', pts, par, ax, 90)
    # aba de cola na borda esquerda do Verso -> por dentro da Lateral direita
    G = R(max(8, min(15, 0.5 * L)))
    yb = R(max(bot['V'], bot['LD']) + 1.0); yt = R(Hs - 1.0)
    ch = R(min(4.0, G * 0.3))
    gp = [(0, yb), (-G, R(yb + (ch if not auto else G + 2.0))), (-G, R(yt - ch)), (0, yt)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, yb), (0, yt)], 90)
    gc = cola_recuada(gp, [(0, yb), (0, yt)])
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- meias-tampas e alcas
    rl = R(Wl / 2 - t / 2)                                               # meia-tampa: para no meio com t/2 de folga (2 alcas costas com costas)
    Tt = R(min(18.0, 6.0 + 1.5 + 2 * t + 1.0 + 8.0))                        # (banca corte r1) lingueta entra >= 8 mm na fenda
    wt = R(min(32, 0.32 * Wc))
    for k, xa, xb in (('V', x[0], x[1]), ('F', x[2], x[3])):
        top = rect(xa, Hh, xb, Hh + rl)
        pc.add('TE' + k, 'Meia-tampa ' + ('de tras' if k == 'V' else 'da frente'), 'Half lid ' + ('back' if k == 'V' else 'front'), 'face', top, k, [(xa, Hh), (xb, Hh)], 90)
        y0 = R(Hh + rl); y1 = R(y0 + Hc)
        y1f = R(y1 - 1.0)                       # topo da alca da Frente 1 mm abaixo: a lingueta da a volta em 2 camadas
        ytop = y1 if k == 'V' else y1f
        hpts = [(xa, y0), (xb, y0), (xb, ytop), (xa, ytop)]
        if k == 'V':
            xm = (xa + xb) / 2
            hpts = [(xa, y0), (xb, y0), (xb, y1), (R(xm + wt / 2), y1), (R(xm - wt / 2), y1), (xa, y1)]
        hp = fillet(hpts, {2: 4.0, len(hpts) - 1: 4.0})
        pc.add('AL' + k, 'Alca', 'Handle', 'handle', hp, 'TE' + k, [(xa, y0), (xb, y0)], -90)
        pc.panels['AL' + k].reverso = True           # (banca vinco r1) alca dobra para o lado impresso -> vinco reverso
        ys = R(y1 - 1.0 - 6.0 - 1.5)                # (banca corte r1) centro da fenda: ponte FIXA de 6 mm ate o topo da alca da Frente (furos alinhados nas 2 alcas)
        hb = R(y0 + 8.0); ht = R(ys - 1.5 - 5.0)
        hh = R(min(25.0, ht - hb))                  # (banca vinco/corte r1) furo ate 25 mm de altura quando couber
        assert hh >= 14, 'alca baixa demais para o furo'
        cy = R((hb + ht) / 2); cx = (xa + xb) / 2
        hole = rrect(cx - wh / 2, cy - hh / 2, cx + wh / 2, cy + hh / 2, hh / 2 - 0.01)
        pc.extra_cuts.append({'pts': hole, 'closed': True, 'nome': 'furo da alca'})
        pc.no_art.append({'poly': hole, 'motivo': 'furo da alca', 'tipo': 'proibido'})
        assert ys - 1.5 - (cy + hh / 2) >= 4.99 and cy - hh / 2 - y0 >= 7.99   # pontes da alca
        assert y1f - (ys + 1.5) >= 4.99, 'ponte acima da fenda < 5 mm'
        if k == 'V':
            tab = fillet([(R(xm - wt / 2), y1), (R(xm + wt / 2), y1), (R(xm + wt / 2 - 2), R(y1 + Tt)), (R(xm - wt / 2 + 2), R(y1 + Tt))], {2: 4.0, 3: 4.0})
            pc.add('TR', 'Lingueta da alca', 'Handle lock tab', 'tuck', tab, 'ALV', [(R(xm - wt / 2), y1), (R(xm + wt / 2), y1)], 180)
            pc.no_art.append({'poly': tab, 'motivo': 'lingueta de trava (dobra sobre a alca da Frente; aparece de cabeca para baixo: so cor)', 'tipo': 'evitar_texto'})
            pc.so_cor.append('TR')                       # (banca arte r1) visivel no 3D: so cor, continua o fundo da alca de tras
            pc.so_cor_info = dict(getattr(pc, 'so_cor_info', {}), TR={'cor_de': 'ALV', 'regra_cor': 'mesma cor de fundo da alca de tras (aparece de cabeca para baixo sobre o topo da alca da Frente)'})
        else:
            sl = rrect(cx - wt / 2 - 1.0, ys - 1.5, cx + wt / 2 + 1.0, ys + 1.5, 1.49)
            pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava'})
            pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
            pc.no_art.append({'poly': [(R(cx - wt / 2 - 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), y1f), (R(cx - wt / 2 - 1), y1f)],
                              'motivo': 'coberto pela lingueta do Verso com a caixa fechada', 'tipo': 'evitar_texto'})
    # ---- abas de po das laterais (deitam por baixo das meias-tampas, que vincam 1t acima)
    D = R(min(Wc / 2 - 2.0, max(12.0, 0.5 * Wl)))
    for k, i in (('LE', 1), ('LD', 3)):
        xl, xr = x[i], x[i + 1]
        W = R(xr - xl)
        c = (D - 2.0) * math.tan(math.radians(30))                        # lados a 30 graus da vertical (V de refugo >= 20 com a meia-tampa)
        can = [(1.5, 0), (2.3, 2.0), (R(2.3 + c), D), (R(W - 2.3 - c), D), (W - 2.3, 2.0), (W - 1.5, 0)]
        pts = fillet([(R(xl + u), R(Hs + v)) for u, v in can], {2: 3.0, 3: 3.0})
        pc.add('AP' + k, 'Aba de po', 'Dust flap', 'dust', pts, k, [(R(xl + 1.5), Hs), (R(xr - 1.5), Hs)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (fica sob as meias-tampas)', 'tipo': 'escondido_aceita_sangria'})
    # ---- fundo
    if auto:
        ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
        dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec); yh = R(t)
        for pid, xa, xb in (('FV', x[0], x[1]), ('FF', x[2], x[3])):
            xm = (xa + xb) / 2
            p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm - 0.4, yh - dl), (xm - 0.4, yh - dsh), (xb - 2.0, yh - dsh), (xb - 2.0, yh)]
            n = len(p)
            pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 5: 2, n - 4: 2, n - 3: 1.5, n - 2: 1.0}), 'V' if pid == 'FV' else 'F', [(xa, yh), (R(xb - 2.0), yh)], 90)
        for sid, xc, W, tgt in (('LE', x[1], Wl, 'FV'), ('LD', x[3], R(x[4] - x[3]), 'FF')):
            tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
            tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]
            M = lambda pts: [(R(xc + u_), R(-v_)) for u_, v_ in pts]
            pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
            tp = M(tab)
            pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
            rec = [(R(xc - v_), R(yh - u_)) for u_, v_ in tab]
            pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                            'nota': 'cola no VERSO da abinha; gruda na aba grande vizinha (area "recebe cola", sem verniz). Diagonal: 0 grau armada, 180 achatada.'})
            pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola', 'tipo': 'proibido'})
        pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
        pc.so_cor_info = dict(getattr(pc, 'so_cor_info', {}), FV={'cor_de': 'V'}, FF={'cor_de': 'F'}, FTLE={'cor_de': 'LE'}, FTLD={'cor_de': 'LD'})
        hbot = dl - yh
    elif fundo == '123':                 # geometria da E0004 (aprovada), mesmo x[] do corpo
        e = R(t / 2 + 0.5)
        yh, ys = R(2 * t), R(t)
        dA = R(0.70 * L); dR = R(0.45 * L); wr = R(0.40 * C); k = R(max(8, 0.2 * L)); ch3 = 3.0
        orelha = 3.0 if C < 120 else 4.5
        we = R(wr + 2 * orelha); wn = R(wr - 3)
        dB = R(dR - 1.5)
        xc = Wc / 2
        p1 = [(0, yh), (Wc, yh), (Wc, ys), (Wc - e, ys - H1), (Wc - e, yh - dA), (xc + wr / 2, yh - dA), (xc + wr / 2, yh - dB),
              (xc - wr / 2, yh - dB), (xc - wr / 2, yh - dA), (e, yh - dA), (e, yh - H1)]
        pc.add('F1', 'Fundo 1', 'Bottom flap 1', 'flap', fillet(p1, {4: 3, 5: 1.5, 6: 1.0, 7: 1.0, 8: 1.5, 9: 3}), 'V', [(0, yh), (Wc, yh)], 90)
        ds = R(min(0.28 * C, 0.6 * L, (Wc - wr) / 2 - 1 - e, 0.55 * (Wl - t) - 1.5))   # maleta (C >> L): aba lateral limitada pela largura (chanfro 45 + topo reto >= 1,5 mm)
        for sid in ('LE', 'LD'):
            if sid == 'LE': x_r, su, W = x[1], 1, Wl
            else: x_r, su, W = x[4], -1, R(x[4] - x[3])
            um = R(0.55 * W)
            cm = R(ds - 2.0)
            assert 0.8 + cm < um - 2, 'aba lateral do fundo nao cabe (caixa estreita demais)'
            wf = R(W - 1.5)
            can = fillet([(0, 0), (0.8, 2.0), (0.8 + cm, ds), (um, ds), (wf, 0)], {2: 1.0, 3: 2.0})   # (banca corte) R1 tambem no bico
            pts = [(R(x_r + su * u), R(ys - v)) for u, v in can]
            pc.add('F2' + sid, 'Fundo 2', 'Bottom flap 2', 'flap', pts, sid, [(x_r, ys), (R(x_r + su * wf), ys)], 90)
        Rf = R(Wl - dR); xa, xb = x[2], x[3]; xm = (xa + xb) / 2
        p3 = [(xa, 0), (xb, 0), (xb - e, -H1), (xb - e, -Rf), (xm + we / 2, -Rf), (xm + we / 2, -(Rf + k - ch3)), (xm + we / 2 - ch3, -(Rf + k)),
              (xm - we / 2 + ch3, -(Rf + k)), (xm - we / 2, -(Rf + k - ch3)), (xm - we / 2, -Rf), (xa + e, -Rf), (xa + e, -H1)]
        pc.add('F3', 'Fundo 3', 'Bottom flap 3', 'flap', fillet(p3, {3: 3, 10: 3, 6: 1.5, 7: 1.5}), 'F', [(xa, 0), (xb, 0)], 90)
        for sg in (1, -1):
            pc.extra_cuts.append({'pts': [(R(xm + sg * we / 2), -Rf), (R(xm + sg * wn / 2), -Rf)], 'closed': False, 'nome': 'fenda da trava'})
        pc.so_cor += ['F1', 'F2LE', 'F2LD', 'F3']
        pc.so_cor_info = dict(getattr(pc, 'so_cor_info', {}), F1={'cor_de': 'V'}, F2LE={'cor_de': 'LE'}, F2LD={'cor_de': 'LD'}, F3={'cor_de': 'F'})   # (banca arte)
        pc.checks += [('lingua do fundo 3 nao passa do fundo: Rf + k < L', Rf + k, min(Rf + k, L - 2), 0.01),
                      ('orelhas passam da boca (3 mm por lado; 4,5 se C >= 120)', (we - wr) / 2, orelha, 0.01),
                      ('pescoco folga 1,5 mm por lado na boca', (wr - wn) / 2, 1.5, 0.01),
                      ('fundo 1 + corpo do fundo 3 cobrem a profundidade: dA + Rf >= L + t', max(dA + Rf, Wl), dA + Rf, 0.01)]
        hbot = Rf + k
    else:
        f = fecho_tampa(pc, x, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
        hbot = f['Dl'] + f['Tk']
    # ---- visor na Frente (variacao): faixa de logo embaixo >= 30 % da altura; com fundo encaixado a lingueta do fundo sobe por dentro
    #      da Frente -> borda de baixo da janela >= Tk + 8 (acetato 6 + 2)
    if visor == 'retangular':
        xa, xb = x[2], x[3]
        w = xb - xa; h = Hh - bot['F']
        m = R(max(10.0, 0.18 * min(w, h)))
        yb = R(max(bot['F'] + 0.30 * h, (f['Tk'] + 8.0) if fundo == 'encaixado' else 0.0, bot['F'] + 21.0))
        yv = R(Hh - m)
        assert yv - yb >= 25 and w - 2 * m >= 25, 'visor: Frente pequena demais (janela minima 25 x 25)'
        win = rrect(xa + m, yb, xb - m, yv, 4.0)
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; recebe acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        pc.vlogo = [(R(xa + 3.05), R(bot['F'] + 3.05)), (R(xb - 3.05), R(bot['F'] + 3.05)), (R(xb - 3.05), R(yb - 3.05)), (R(xa + 3.05), R(yb - 3.05))]   # (banca arte r1) faixa inteira abaixo do visor
        pc.checks.append(('visor: borda de baixo >= lingueta do fundo + 8' if fundo == 'encaixado' else 'visor: faixa de logo embaixo >= 21', yb, max(yb, (f['Tk'] + 8.0) if fundo == 'encaixado' else 21.0), 0.001))
    # ---- caixa montada (referencial da faca: Verso em z = 0, caixa atras; Frente em z = -(L+t))
    zr = -Wl / 2
    pl = {'V': ((0, 0, 1.0), 0.0), 'F': ((0, 0, -1.0), Wl), 'LE': ((1.0, 0, 0), Wc), 'LD': ((-1.0, 0, 0), 0.0), 'B': ((0, -1.0, 0), 0.0),
          'T': ((0, 1.0, 0), Hh)}
    pc.box = {'bbox': (0, Wc, 0, R(Hh + Hc), -Wl, 0), 'faces': [], 'fora_ok': ['ALV', 'ALF', 'TR'],
              'planos3d': {k: (tuple(R(c) for c in n), R(d)) for k, (n, d) in pl.items()},
              'planos_extra3d': {'ALCA': ((0, 0, 1.0), R(zr)), 'abas_po_topo': ((0, 1.0, 0), Hs)},          # camada interna (teste com espessura zero)
              'faces3d': {'V': [(0, 0, 0), (Wc, 0, 0), (Wc, Hh, 0), (0, Hh, 0)],
                          'F': [(0, 0, -Wl), (Wc, 0, -Wl), (Wc, Hh, -Wl), (0, Hh, -Wl)],
                          'LE': [(Wc, 0, 0), (Wc, 0, -Wl), (Wc, Hh, -Wl), (Wc, Hh, 0)],
                          'LD': [(0, 0, 0), (0, 0, -Wl), (0, Hh, -Wl), (0, Hh, 0)],
                          'B': [(0, 0, 0), (Wc, 0, 0), (Wc, 0, -Wl), (0, 0, -Wl)],
                          'T': [(0, Hh, 0), (Wc, Hh, 0), (Wc, Hh, -Wl), (0, Hh, -Wl)]}}
    if fundo == 'encaixado':
        pc.box['planos_extra3d']['abas_po_fundo'] = ((0, -1.0, 0), R(-t))
    # ---- arte
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append(dict({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}, **({'area_logo': pc.vlogo} if k == 'F' and getattr(pc, 'vlogo', None) else {})))
    pc.art.append({'panel': 'TEF', 'up3d': (0, 0, 1), 'nota': 'meia-tampa da frente: para cima = em direcao a alca (le-se de frente)'})
    pc.art.append({'panel': 'TEV', 'up3d': (0, 0, -1), 'nota': 'meia-tampa de tras: para cima = em direcao a alca (le-se por tras)'})
    pc.art.append({'panel': 'ALF', 'up3d': (0, 1, 0), 'nota': 'alca da frente (faixa estreita acima e abaixo do furo; a lingueta do Verso cobre o topo)'})
    pc.art.append({'panel': 'ALV', 'up3d': (0, 1, 0), 'nota': 'alca de tras'})
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('meia-tampa = (L + t)/2 - t/2', rl, Wl / 2 - t / 2, 0.01),
                  ('laterais 1t abaixo do vinco das meias-tampas', Hh - Hs, t, 0.001),
                  ('abas de po das 2 laterais com folga >= 4 mm entre as pontas', min(0.0, Wc - 2 * D - 4.0), 0.0, 0.001)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % R(x[4] - x[3]))]
    pc.cotas_v = [(-hbot, 0, '%.1f' % hbot), (0, Hh, '%.1f' % Hh), (Hh, Hh + rl, '%.1f' % rl), (Hh + rl, Hh + rl + Hc, '%.1f' % Hc)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
