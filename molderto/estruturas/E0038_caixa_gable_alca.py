# -*- coding: utf-8 -*-
"""E0038 - Caixa com alca (gable box / caixa casinha com alca). Cartao.
Corpo colado de 4 paredes; laterais terminam em triangulo (oitao); Frente e Verso continuam em telhado inclinado e em alca vertical
com furo. As 2 alcas encostam costas com costas e travam com a lingueta do Verso enfiada na fenda da Frente (sem cola, reabre).
Abas nos lados inclinados do oitao entram por baixo do telhado. Fundo: encaixado (tampa + lingueta), automatico (crash lock) ou 1-2-3 (snap lock, sem cola).
C x L x A = medida interna do corpo (A = altura da parede ate o inicio do telhado).
Visor (29/11): janela na Frente (retangular ou redonda), acetato colado por dentro com 8 mm de sobra.
Uso: python E0038_caixa_gable_alca.py C L A [t] [--var fundo=encaixado|automatico|123] [--var telhado=auto|mm] [--var visor=nao|retangular|redondo]"""
import math
import numpy as np
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rect, fillet, rrect, cli, FOLGA
from molderto_pecas import cola_recuada, fecho_tampa, H1, SH

CODE, SLUG = 'E0038', 'caixa_gable_alca'
SIZES = [(80, 50, 80), (120, 70, 110), (180, 90, 150)]


def build(C, L, A, t=0.4, fundo='encaixado', telhado='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fundo in ('encaixado', 'automatico', '123'), 'fundo = encaixado, automatico ou 123'
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    tri = fundo == '123'
    assert 60 <= C <= 300 and 35 <= L <= 160 and L <= C and A >= 40, 'C 60 a 300; L 35 a 160 (L <= C); A >= 40'
    Wc = R(C + t); Wl = R(L + t)
    hr = R(0.5 * Wl if telhado == 'auto' else float(telhado))           # altura do telhado (45 graus no auto)
    assert 0.3 * Wl <= hr <= 1.2 * Wl, 'telhado entre 0,3 L e 1,2 L'
    Hc = R(max(42, min(60, 0.3 * C + 12)))                               # altura da alca acima da cumeeira (banca 27/11: min 42)
    wh = R(min(90, 0.62 * Wc))                                           # furo da alca (oval), altura calculada pelas pontes
    assert Wc - wh >= 20, 'C pequeno demais para o furo da alca'
    st = Structure(CODE, SLUG, 'Caixa com alca (gable / casinha)', 'Gable box with handle', 'Formatos especiais',
                   'gable box (telhado + alca travada), fundo %s' % {'encaixado': 'encaixado (ECMA A20)', 'automatico': 'automatico (ECMA A60)', '123': '1-2-3 / snap lock (familia ECMA A60, sem cola)'}[fundo],
                   {'C': C, 'L': L, 'A': A, 'telhado_mm': hr}, t, 'Cartao duplex/triplex 300 a 350 g', {'fundo': fundo, 'telhado': telhado, 'visor': visor},
                   ['Fibra do cartao na horizontal. Vincar todas as linhas azuis.'] +
                   (['Visor: colar o acetato (janela + 8 mm de sobra em volta) por DENTRO da Frente antes de fechar o corpo; a cola so na moldura, nunca nos vincos. Moldura de 8 mm por dentro sem verniz/laminacao. Ao montar o fundo, nao apoiar no acetato.' + (' Visor redondo: acetato quadrado com lado = diametro da janela + 16 mm.' if visor == 'redondo' else ' Acetato = janela + 16 mm em cada medida.')] if visor != 'nao' else []) +
                   [
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Lateral direita.' + (' Fundo automatico: ver passo 3.' if fundo == 'automatico' else ''),
                    ('Fundo: abas de po para dentro, tampa do fundo e lingueta por dentro da Frente.' if fundo == 'encaixado' else
                     'Fundo 1-2-3 (sem cola): (1) dobrar para dentro a aba grande do Verso (a da boca); (2) as 2 abas laterais por cima; (3) a aba da Frente, empurrando a lingua pela boca ate as orelhas travarem por dentro. Produto leve (caixa carregada pela alca): ate 0,7 kg em cartao 350 g; ate 0,5 kg se C > 150 mm ou em cartao 300 g. Mais pesado: fundo automatico.' if tri else
                     'Fundo automatico: antes de fechar o corpo, voltar as abinhas de cola pelas diagonais e colar no verso (tracejado verde); colar o corpo achatado. Ao abrir, o fundo arma sozinho.'),
                    'Colocar o produto.',
                    'Topo: dobrar para dentro as 4 abas dos oitoes (triangulos das laterais). Baixar os 2 telhados por cima delas.',
                    'Encostar as 2 alcas costas com costas, dobrar a lingueta do Verso por cima da alca da Frente e enfiar a ponta na fenda. Os furos ficam alinhados para segurar.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    x = [0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
    auto = fundo == 'automatico'
    assert not auto or A >= 0.75 * L + 10, 'fundo automatico: A >= 0,75 L + 10'
    Hh = R(A + (4 if tri else 3) * t)     # 1-2-3: 3 camadas no fundo (aba 1 + abas 2 + aba 3) -> +1t
    if tri:
        assert C <= 200 and L <= 1.6 * C, 'fundo 1-2-3: C ate 200 mm (produto leve); acima usar fundo automatico'
        bot = {'V': R(2 * t), 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    elif auto:
        bot = {'V': R(t), 'F': R(t), 'LE': 0.0, 'LD': 0.0}
    else:
        bot = {'V': 0.0, 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    Hs = R(Hh - t)                       # oitao 1t abaixo do telhado (as abas do oitao ficam por baixo do telhado)
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    ids = ['V', 'LE', 'F', 'LD']
    ape = {}
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        if k in ('V', 'F'):
            pts = rect(x[i], bot[k], x[i + 1], Hh)
            top_k = Hh
        else:
            xm = R((x[i] + x[i + 1]) / 2) if k == 'LE' else R(x[i] + Wl / 2)
            ape[k] = (xm, R(Hs + hr - t))
            pts = [(x[i], bot[k]), (x[i + 1], bot[k]), (x[i + 1], Hs), ape[k], (x[i], Hs)]
            top_k = Hs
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
    # ---- telhados e alcas
    alpha = math.atan2(hr, Wl / 2)                                      # inclinacao do telhado
    rl = R(math.hypot(Wl / 2, hr) - (t / 2) / math.cos(alpha) * 0 - t / 2)   # para na cumeeira com t/2 de folga (2 alcas costas com costas)
    fold_r = R(90 - math.degrees(alpha))                                 # parede vertical -> telhado
    Tt = R(max(10, min(14, 0.25 * Hc)))                                  # lingueta de trava da alca
    wt = R(min(32, 0.32 * Wc))
    for k, xa, xb in (('V', x[0], x[1]), ('F', x[2], x[3])):
        roof = rect(xa, Hh, xb, Hh + rl)
        pc.add('TE' + k, 'Telhado ' + ('de tras' if k == 'V' else 'da frente'), 'Roof ' + ('back' if k == 'V' else 'front'), 'face', roof, k, [(xa, Hh), (xb, Hh)], fold_r)
        y0 = R(Hh + rl); y1 = R(y0 + Hc)
        y1f = R(y1 - 1.0)                       # (banca 27/11, vinco) topo da alca da Frente 1 mm abaixo: a lingueta da a volta em 2 camadas
        ytop = y1 if k == 'V' else y1f
        hpts = [(xa, y0), (xb, y0), (xb, ytop), (xa, ytop)]
        if k == 'V':   # lingueta de trava no meio do topo da alca do Verso
            xm = (xa + xb) / 2
            hpts = [(xa, y0), (xb, y0), (xb, y1), (R(xm + wt / 2), y1), (R(xm - wt / 2), y1), (xa, y1)]
        hp = fillet(hpts, {2: 4.0, len(hpts) - 1: 4.0})
        pc.add('AL' + k, 'Alca', 'Handle', 'handle', hp, 'TE' + k, [(xa, y0), (xb, y0)], -fold_r)
        # (banca 27/11, vinco+corte) fenda Tt - 5 abaixo do topo da Frente (lingueta entra 5 mm), 3 mm de altura R1,5;
        # furo: ponte >= 5 mm ate a fenda e >= 8 mm ate o vinco da alca
        ys = R(y1f - (Tt - 5.0)) if k == 'F' else R(y1 - 1.0 - (Tt - 5.0))
        hb = R(y0 + 8.0); ht = R(ys - 1.5 - 5.0)
        hh = R(min(20.0, ht - hb))
        assert hh >= 14, 'alca baixa demais para o furo'
        cy = R((hb + ht) / 2); cx = (xa + xb) / 2
        hole = rrect(cx - wh / 2, cy - hh / 2, cx + wh / 2, cy + hh / 2, hh / 2 - 0.01)
        pc.extra_cuts.append({'pts': hole, 'closed': True, 'nome': 'furo da alca'})
        pc.no_art.append({'poly': hole, 'motivo': 'furo da alca', 'tipo': 'proibido'})
        assert ys - 1.5 - (cy + hh / 2) >= 4.99 and cy - hh / 2 - y0 >= 7.99   # pontes da alca
        if k == 'V':
            tab = fillet([(R(xm - wt / 2), y1), (R(xm + wt / 2), y1), (R(xm + wt / 2 - 2), R(y1 + Tt)), (R(xm - wt / 2 + 2), R(y1 + Tt))], {2: 4.0, 3: 4.0})
            pc.add('TR', 'Lingueta da alca', 'Handle lock tab', 'tuck', tab, 'ALV', [(R(xm - wt / 2), y1), (R(xm + wt / 2), y1)], 180)
            pc.no_art.append({'poly': tab, 'motivo': 'lingueta de trava (dobra sobre a alca da Frente; aparece de cabeca para baixo: so cor)', 'tipo': 'evitar_texto'})
        else:
            sl = rrect(cx - wt / 2 - 1.0, ys - 1.5, cx + wt / 2 + 1.0, ys + 1.5, 1.49)
            pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava'})
            pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
            # (banca 27/11, arte) sombra da lingueta dobrada sobre a alca da Frente
            pc.no_art.append({'poly': [(R(cx - wt / 2 - 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), y1f), (R(cx - wt / 2 - 1), y1f)],
                              'motivo': 'coberto pela lingueta do Verso com a caixa fechada', 'tipo': 'evitar_texto'})
    # ---- abas dos oitoes (lados inclinados do triangulo das laterais), deitam por baixo do telhado
    Df = R(max(8, min(22, 0.3 * math.hypot(Wl / 2, hr))))
    for k, i in (('LE', 1), ('LD', 3)):
        xm, ya = ape[k]
        xl, xr = x[i], x[i + 1]
        hgt = lambda xx: (Hs + (ya - Hs) * (xx - xl) / (xm - xl)) if xx <= xm else (Hs + (ya - Hs) * (xr - xx) / (xr - xm))
        ins = {}
        sa, ca = math.sin(alpha), math.cos(alpha)
        D = R(min(Df, (Wl / 2 - 3.5 - 10.0) / sa))
        for side, lo, hi in (('a', xl + 2.0 + D * sa, xm - 1.5), ('b', xm + 1.5, xr - 2.0 - D * sa)):
            a0 = (R(lo), R(hgt(lo))); a1 = (R(hi), R(hgt(hi)))
            no = np.array([-sa, ca]) if side == 'a' else np.array([sa, ca])   # normal para fora da aresta (no plano)
            # pontas perpendiculares a aresta: na faca nao invadem o telhado (2 mm), dobradas nao passam da cumeeira nem descem abaixo do beiral
            b1 = (R(a1[0] + no[0] * D), R(a1[1] + no[1] * D)); b0 = (R(a0[0] + no[0] * D), R(a0[1] + no[1] * D))
            fl = fillet([a0, a1, b1, b0], {2: 2.0, 3: 2.0})
            pid = 'AO' + k + side
            pc.add(pid, 'Aba do oitao', 'Gable flap', 'dust', fl, k, [a0, a1], 90)
            pc.no_art.append({'poly': fl, 'motivo': 'aba escondida (fica sob o telhado)', 'tipo': 'escondido_aceita_sangria'})
            ins[side] = (a0, a1)
        P = pc.panels[k].pts      # (xl,bot),(xr,bot),(xr,Hs),apice,(xl,Hs)
        pc.panels[k].pts = [P[0], P[1], P[2], ins['b'][1], ins['b'][0], P[3], ins['a'][1], ins['a'][0], P[4]]
    # ---- fundo
    if auto:
        ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
        dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec); yh = R(t)
        for pid, xa, xb in (('FV', x[0], x[1]), ('FF', x[2], x[3])):
            xm = (xa + xb) / 2
            p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm - 0.4, yh - dl), (xm - 0.4, yh - dsh), (xb - 2.0, yh - dsh), (xb - 2.0, yh)]   # (banca 27/11, corte) lado da abinha recua 2 mm
            n = len(p)
            pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 5: 2, n - 4: 2, n - 3: 1.5, n - 2: 1.0}), 'V' if pid == 'FV' else 'F', [(xa, yh), (R(xb - 2.0), yh)], 90)
        for sid, xc, W, tgt in (('LE', x[1], Wl, 'FV'), ('LD', x[3], R(x[4] - x[3]), 'FF')):
            tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
            tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]   # (28/11, banca corte) borda da abinha a >= 20 graus da aba grande (antes V de refugo de 6-17 graus na quina)
            M = lambda pts: [(R(xc + u_), R(-v_)) for u_, v_ in pts]
            pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
            tp = M(tab)
            pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
            rec = [(R(xc - v_), R(yh - u_)) for u_, v_ in tab]
            pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                            'nota': 'cola no VERSO da abinha; gruda na aba grande vizinha (area "recebe cola", sem verniz). Diagonal: 0 grau armada, 180 achatada.'})
            pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola', 'tipo': 'proibido'})
        pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
        hbot = dl - yh
    elif tri:
        # (29/11) fundo 1-2-3 / snap lock = mesmo desenho aprovado da E0004 (ordem V, LE, F, LD igual)
        e = R(t / 2 + FOLGA)
        b2, b1 = R(2 * t), R(t)
        dA = R(0.70 * L); dR = R(0.45 * L); wr = R(0.40 * C); orelha = 3.0 if C < 120 else 4.5
        ch = R(orelha + 1.0)                 # (banca 29/11, corte) ponta da lingua = boca - 2 mm (entra sem forcar)
        k3 = R(max(8, 0.2 * L, ch + 3.0))     # (banca 29/11, vinco) ombro reto da orelha >= 3 mm
        we = R(wr + 2 * orelha); wn = R(wr - 3)
        dB = R(dR - 1.5)
        xc = Wc / 2
        p1 = [(0, b2), (Wc, b2), (Wc, b1), (Wc - e, b1 - H1), (Wc - e, b2 - dA), (xc + wr / 2, b2 - dA), (xc + wr / 2, b2 - dB),
              (xc - wr / 2, b2 - dB), (xc - wr / 2, b2 - dA), (e, b2 - dA), (e, b2 - H1)]
        pc.add('F1', 'Fundo 1', 'Bottom flap 1', 'flap', fillet(p1, {4: 3, 5: 1.5, 6: 1.0, 7: 1.0, 8: 1.5, 9: 3}), 'V', [(0, b2), (Wc, b2)], 90)
        ds = R(min(0.28 * C, 0.6 * L, (Wc - wr) / 2 - 1 - e, 0.55 * Wl - 3.0))   # gable largo e raso (C ~ 2L): aba 2 limitada pela largura da lateral
        for sid in ('LE', 'LD'):
            if sid == 'LE': x_r, su, W = x[1], 1, Wl
            else: x_r, su, W = x[4], -1, R(x[4] - x[3])
            um = R(0.55 * W); cm = R(ds - 2.0)
            assert 1.8 + cm < um - 2, 'aba lateral do fundo nao cabe (caixa estreita demais)'
            wf = R(W - 1.5)
            can = fillet([(1.0, 0), (1.8, 2.0), (1.8 + cm, ds), (um, ds), (wf, 0)], {3: 2.0})   # (banca 29/11, corte) 1 mm reto no inicio: sem V de 35 graus na quina
            pts = [(R(x_r + su * u), R(b1 - v)) for u, v in can]
            pc.add('F2' + sid, 'Fundo 2', 'Bottom flap 2', 'flap', pts, sid, [(R(x_r + su * 1.0), b1), (R(x_r + su * wf), b1)], 90)   # vinco comeca 1 mm depois da quina (borda reta de 1 mm no corpo)
        Rf = R(Wl - dR); xa, xb = x[2], x[3]; xm = (xa + xb) / 2
        p3 = [(xa, 0), (xb, 0), (xb - e, -H1), (xb - e, -Rf), (xm + we / 2, -Rf), (xm + we / 2, -(Rf + k3 - ch)), (xm + we / 2 - ch, -(Rf + k3)),
              (xm - we / 2 + ch, -(Rf + k3)), (xm - we / 2, -(Rf + k3 - ch)), (xm - we / 2, -Rf), (xa + e, -Rf), (xa + e, -H1)]
        pc.add('F3', 'Fundo 3', 'Bottom flap 3', 'flap', fillet(p3, {3: 3, 10: 3, 6: 1.5, 7: 1.5}), 'F', [(xa, 0), (xb, 0)], 90)
        for sg in (1, -1):
            pc.extra_cuts.append({'pts': [(R(xm + sg * we / 2), -Rf), (R(xm + sg * wn / 2), -Rf)], 'closed': False, 'nome': 'fenda da trava'})
        pc.so_cor += ['F1', 'F2LE', 'F2LD', 'F3']
        pc.so_cor_info = dict(getattr(pc, 'so_cor_info', {}), F3={'nota': 'face vista por baixo da caixa montada = Fundo 3 (por fora); sugerir a cor da Frente', 'cor_de': 'F'})
        pc.checks += [('ombro reto da orelha >= 3 mm (k - ch)', k3 - ch >= 3, True, 0),
                      ('ponta da lingua 2 mm mais estreita que a boca', R(wr - (we - 2 * ch)), 2.0, 0.01),
                      ('lingua do fundo 3 nao passa do fundo: Rf + k < L', Rf + k3 < L, True, 0),
                      ('orelhas passam da boca', (we - wr) / 2, orelha, 0.01),
                      ('pescoco folga 1,5 mm por lado na boca', (wr - wn) / 2, 1.5, 0.01),
                      ('fundo 1 + corpo do fundo 3 cobrem a profundidade: dA + Rf >= L + t', dA + Rf >= Wl, True, 0)]
        hbot = R(Rf + k3)
    else:
        f = fecho_tampa(pc, x, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
        hbot = f['Dl'] + f['Tk']
    logo_area = None
    # ---- visor na Frente (29/11)
    if visor != 'nao':
        xa, xb = x[2], x[3]; w = xb - xa
        m = R(max(13.0, 0.15 * w))                         # (banca 29/11, vinco) moldura lateral: acetato 8 mm + 5 mm livres ate o vinco
        mt = R(max(13.0, 0.12 * Hh))                       # (banca 29/11, vinco) ate o vinco do telhado: acetato a >= 5 mm
        if fundo == 'encaixado':
            yb_min = R(f['Tk'] + 8.0 + 4.0)                # lingueta da tampa do fundo entra Tk por dentro da Frente: acetato acima dela
        elif tri:
            yb_min = R(t + 12.0)
        else:
            yb_min = R(t + 12.0)
        ya = R(max(yb_min, 0.40 * Hh)); yb = R(min(Hh - mt, ya + max(0.48 * Hh, 30.0)))   # (29/11) faixa de baixo (~40%) fica para a logo
        assert yb - ya >= 18 and w - 2 * m >= 24, 'visor: caixa pequena demais (Frente precisa de janela >= 24 x 18 mm; aumentar A ou C)'
        if visor == 'redondo':
            r = R(min((w - 2 * m) / 2, (yb - ya) / 2))
            vp = [(R(px), R(py)) for px, py in __import__('molderto').circle((xa + xb) / 2, (ya + yb) / 2, r)]
        else:
            vp = rrect(xa + m, ya, xb - m, yb, 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura/refugo: a sangria entra 3 mm; acetato colado por dentro com 8 mm de sobra; moldura de 8 mm por DENTRO sem verniz/laminacao)', 'tipo': 'proibido', 'sangria_entra': True})
        vb = Polygon(vp).bounds
        b0 = bot['F']
        lw = R(min(w - 2 * 6.0, 2.2 * (vb[1] - b0 - 12.0)))
        logo_area = rect(R((xa + xb) / 2 - lw / 2), R(b0 + 6.0), R((xa + xb) / 2 + lw / 2), R(vb[1] - 6.0)) if vb[1] - b0 - 12.0 >= 12 else None
        pc.checks += [('visor: moldura >= 13 mm ate os vincos da Frente', min(vb[0] - xa, xb - vb[2], Hh - vb[3]) >= 12.99, True, 0),
                      ('acetato (janela + 8 mm) a >= 5 mm dos vincos', min(vb[0] - xa, xb - vb[2], Hh - vb[3]) - 8 >= 4.99, True, 0),
                      ('visor acima da lingueta/abas do fundo + 8 mm de acetato', vb[1] >= yb_min - 0.01, True, 0)]
    # ---- caixa montada (referencial da faca: Verso em z = 0, caixa atras)
    zr = -Wl / 2; yr = Hh + hr
    pl = {'V': ((0, 0, 1.0), 0.0), 'F': ((0, 0, -1.0), Wl), 'LE': ((1.0, 0, 0), Wc), 'LD': ((-1.0, 0, 0), 0.0), 'B': ((0, -1.0, 0), 0.0)}
    nV = (0.0, math.cos(alpha), math.sin(alpha)); nF = (0.0, math.cos(alpha), -math.sin(alpha))
    pl['TV'] = (nV, R(nV[1] * Hh))
    pl['TF'] = (nF, R(nF[1] * Hh + nF[2] * (-Wl)))
    pc.box = {'bbox': (0, Wc, 0, R(yr + Hc), -Wl, 0), 'faces': [], 'fora_ok': ['ALV', 'ALF', 'TR'],
              'planos3d': {k: (tuple(R(c) for c in n), R(d)) for k, (n, d) in pl.items()},
              'planos_extra3d': {'ALCA': ((0, 0, 1.0), R(zr))},
              'faces3d': {'V': [(0, 0, 0), (Wc, 0, 0), (Wc, Hh, 0), (0, Hh, 0)],
                          'F': [(0, 0, -Wl), (Wc, 0, -Wl), (Wc, Hh, -Wl), (0, Hh, -Wl)],
                          'LE': [(Wc, 0, 0), (Wc, 0, -Wl), (Wc, Hh, -Wl), (Wc, yr, zr), (Wc, Hh, 0)],
                          'LD': [(0, 0, 0), (0, 0, -Wl), (0, Hh, -Wl), (0, yr, zr), (0, Hh, 0)],
                          'B': [(0, 0, 0), (Wc, 0, 0), (Wc, 0, -Wl), (0, 0, -Wl)],
                          'TV': [(0, Hh, 0), (Wc, Hh, 0), (Wc, yr, zr), (0, yr, zr)],
                          'TF': [(0, Hh, -Wl), (Wc, Hh, -Wl), (Wc, yr, zr), (0, yr, zr)]}}
    # a planos3d exige corpo convexo (n.p <= d): a alca fica acima da cumeeira -> plano da alca e 'extra'; tira o teste de 'fora' da alca
    # ---- arte
    for k in ('F', 'V', 'LE', 'LD'):
        if k == 'F' and visor != 'nao' and logo_area:
            pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'Frente com visor: logo na faixa abaixo da janela', 'area_logo': [(R(a), R(b)) for a, b in logo_area[:1] + logo_area[1:]]})
            continue
        pc.art.append(dict({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}, **({'nota': 'Frente com visor: logo na faixa abaixo da janela'} if (k == 'F' and visor != 'nao') else {})))
    pc.art.append({'panel': 'TEF', 'up3d': (0, 1, 0), 'nota': 'telhado da frente: para cima = em direcao a cumeeira'})
    pc.art.append({'panel': 'TEV', 'up3d': (0, 1, 0), 'nota': 'telhado de tras'})
    pc.art.append({'panel': 'ALF', 'up3d': (0, 1, 0), 'nota': 'alca da frente (faixa estreita acima e abaixo do furo; a lingueta do Verso cobre o topo)'})
    pc.art.append({'panel': 'ALV', 'up3d': (0, 1, 0), 'nota': 'alca de tras'})
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('telhado vinco a vinco = raiz((L+t)^2/4 + h^2) - t/2', rl, math.hypot(Wl / 2, hr) - t / 2, 0.01),
                  ('oitao 1t abaixo do vinco do telhado', Hh - Hs, t, 0.001)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % R(x[4] - x[3]))]
    pc.cotas_v = [(-hbot, 0, '%.1f' % hbot), (0, Hh, '%.1f' % Hh), (Hh, Hh + rl, '%.1f' % rl), (Hh + rl, Hh + rl + Hc, '%.1f' % Hc)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
