# -*- coding: utf-8 -*-
"""E0094 - Caixa casinha (telhado de 2 aguas com cumeeira travada; janelas e porta opcionais). Cartao.
Corpo colado de 4 paredes (mesmo corpo, oitoes e fundos aprovados da E0038): as laterais terminam em triangulo (oitao) com abas
que deitam por baixo do telhado; Frente e Verso continuam em telhado inclinado. SEM alca: o telhado da Frente termina numa
CUMEEIRA (aba de 2 x inclinacao) que deita por fora sobre o telhado de tras, com lingueta central cuja ponta (meio vinco) entra
numa fenda do telhado de tras (sem cola, abre e fecha) - mesmo fecho aprovado da E0091.
Janelas (variacao): 2 janelas com cruz na Frente (ou 1, se a Frente for estreita) + olho de boi redondo em cada oitao.
Porta (variacao): porta em arco que ABRE (corte em 3 lados + contra-vinco de dobradica a esquerda).
Natal (casinha de biscoito/gengibre), lembrancinha de festa, chas, doces, kit presente.
C x L x A = medida interna do corpo (C = largura da Frente/beiral; L = profundidade = largura do oitao; A = altura da parede ate o beiral).
Fita (variacao, 03/12 4h17): 2 furos de fita no telhado de tras, logo abaixo da cumeeira (pendurar na arvore; no por dentro; ate 150 g).
Chamine (variacao, 03/12 4h17): 2a peca - tubo de 4 paredes com a base cortada na inclinacao do telhado + 4 abinhas que colam no telhado de tras.
Uso: python E0094_caixa_casinha.py C L A [t] [--var fundo=encaixado|automatico|123] [--var telhado=auto|mm] [--var janelas=nao|sim] [--var porta=nao|abre] [--var fita=nao|sim] [--var chamine=nao|sim]"""
import math
import numpy as np
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rect, fillet, rrect, circle, cli, FOLGA
from molderto_pecas import cola_recuada, fecho_tampa, H1, SH

CODE, SLUG = 'E0094', 'caixa_casinha'
SIZES = [(70, 50, 60), (100, 70, 90), (150, 100, 120)]


def build(C, L, A, t=0.45, fundo='encaixado', telhado='auto', janelas='nao', porta='nao', fita='nao', chamine='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fundo in ('encaixado', 'automatico', '123'), 'fundo = encaixado, automatico ou 123'
    assert janelas in ('nao', 'sim'), 'janelas = nao ou sim'
    assert porta in ('nao', 'abre'), 'porta = nao ou abre'
    assert fita in ('nao', 'sim'), 'fita = nao ou sim'
    assert chamine in ('nao', 'sim'), 'chamine = nao ou sim'
    tri = fundo == '123'
    assert 60 <= C <= 300 and 45 <= L <= 200 and L <= C and 45 <= A <= 300, 'C 60 a 300; L 45 a 200 (L <= C); A 45 a 300'
    assert 0.3 <= t <= 0.6, 'espessura 0,3 a 0,6 mm (cartao 250 a 400 g)'
    Wc = R(C + t); Wl = R(L + t)
    hr = R(0.5 * Wl if telhado == 'auto' else float(telhado))           # altura do telhado (45 graus no auto)
    assert 0.3 * Wl <= hr <= 1.0 * Wl, 'telhado entre 0,3 L e 1,0 L (inclinacao ~31 a 63 graus)'
    var = {'fundo': fundo, 'telhado': telhado}
    if janelas != 'nao': var['janelas'] = janelas
    if porta != 'nao': var['porta'] = porta
    if fita != 'nao': var['fita'] = fita
    if chamine != 'nao': var['chamine'] = chamine
    st = Structure(CODE, SLUG, 'Caixa casinha (telhado de 2 águas)', 'House box (gable roof)', 'Formatos especiais',
                   'casinha: corpo colado de 4 paredes com oitões nas laterais + telhado de 2 águas com cumeeira travada por lingueta (sem cola); fundo %s' % {'encaixado': 'encaixado (ECMA A20)', 'automatico': 'automático (ECMA A60)', '123': '1-2-3 / snap lock (sem cola)'}[fundo],
                   {'C': C, 'L': L, 'A': A, 'telhado_mm': hr}, t, 'Cartão duplex/triplex 300 a 350 g (C acima de 200: 350 a 400 g)', var,
                   ['Fibra do cartão na horizontal (paralela ao beiral). Vincar todas as linhas azuis; pré-dobrar a cumeeira e as dobradiças dos telhados.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Lateral direita.' + (' Fundo automático: ver passo 3.' if fundo == 'automatico' else ''),
                    ('Fundo: abas de pó para dentro, tampa do fundo e lingueta por dentro da Frente.' if fundo == 'encaixado' else
                     'Fundo 1-2-3 (sem cola): (1) dobrar para dentro a aba grande do Verso; (2) as 2 abas laterais por cima; (3) a aba da Frente, empurrando a língua pela boca até as orelhas travarem. Produto leve (até 0,5 kg).' if tri else
                     'Fundo automático: antes de fechar o corpo, voltar as abinhas de cola pelas diagonais e colar no verso (tracejado verde); colar o corpo achatado. Ao abrir, o fundo arma sozinho.'),
                    'Colocar o produto.',
                    'Topo: dobrar para dentro as 4 abas dos oitões (triângulos das laterais). Baixar primeiro o telhado de TRÁS e depois o da FRENTE por cima das abas.',
                    'Dobrar a CUMEEIRA do telhado da Frente por cima do telhado de trás; dobrar a ponta da lingueta no meio vinco e enfiar na fenda. Sem cola: para abrir, puxar a lingueta.'])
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
    # ---- telhados + cumeeira travada (fecho da E0091)
    alpha = math.atan2(hr, Wl / 2)                                      # inclinacao do telhado
    hyp = math.hypot(Wl / 2, hr)                                        # beiral -> cumeeira (vinco a vinco)
    fold_r = R(90 - math.degrees(alpha))                                 # parede vertical -> telhado
    rlV = R(hyp - t / 2)                 # telhado de tras para t/2 antes da cumeeira
    rlF = R(hyp + t)                     # (banca vinco r1) telhado da frente vai ate a cumeeira e da a volta por cima da espessura do de tras (+t: cumeeira rente)
    Kc = R(max(10.0, min(16.0, 0.15 * hyp)))                            # aba da cumeeira (deita sobre o telhado de tras)
    w = R(min(max(0.25 * C, 18.0), 40.0))                                # largura da lingueta
    tip = 6.0
    P1 = R(Kc + 6.0)                     # meio vinco da lingueta = sobre a fenda (distancia da cumeeira)
    Plg = R(P1 + tip)
    hs = 1.0                             # fenda 2 mm, pontas R1 (banca corte E0091)
    assert rlV - (P1 + hs) >= 12.0, 'telhado curto demais para a fenda da lingueta (aumente L ou o telhado)'
    TV = rect(x[0], Hh, x[1], R(Hh + rlV))
    pc.add('TEV', 'Telhado de trás', 'Back roof', 'face', TV, 'V', [(x[0], Hh), (x[1], Hh)], fold_r)
    TF = rect(x[2], Hh, x[3], R(Hh + rlF))
    pc.add('TEF', 'Telhado da frente', 'Front roof', 'face', TF, 'F', [(x[2], Hh), (x[3], Hh)], fold_r)
    yc = R(Hh + rlF); xa, xb = x[2], x[3]; xcF = R((xa + xb) / 2)
    cap = [(xa, yc), (xb, yc), (xb, R(yc + Kc)), (R(xcF + w / 2), R(yc + Kc)), (R(xcF + w / 2), R(yc + P1)), (R(xcF - w / 2), R(yc + P1)), (R(xcF - w / 2), R(yc + Kc)), (xa, R(yc + Kc))]
    cap = fillet(cap, {2: 2.0, 3: 1.0, 6: 1.0, 7: 2.0})
    pc.add('CU', 'Cumeeira', 'Ridge cap', 'tab', cap, 'TEF', [(xa, yc), (xb, yc)], R(2 * math.degrees(alpha)))
    lp = fillet([(R(xcF - w / 2), R(yc + P1)), (R(xcF + w / 2), R(yc + P1)), (R(xcF + w / 2), R(yc + Plg)), (R(xcF - w / 2), R(yc + Plg))], {2: 2.5, 3: 2.5})
    lpp = pc.add('LP', 'Ponta da lingueta', 'Tongue tip', 'tab', lp, 'CU', [(R(xcF - w / 2), R(yc + P1)), (R(xcF + w / 2), R(yc + P1))], 90)
    lpp.meio_vinco = True
    pc.no_art.append({'poly': lp, 'motivo': 'ponta da lingueta (entra na fenda, fica dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    xcV = R((x[0] + x[1]) / 2)
    ys = R(Hh + hyp - P1)                # fenda no telhado de tras: P1 abaixo da cumeeira
    sl = rrect(R(xcV - w / 2 - 1.0), R(ys - hs), R(xcV + w / 2 + 1.0), R(ys + hs), hs)
    pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da lingueta'})
    pc.no_art.append({'poly': sl, 'motivo': 'fenda da lingueta', 'tipo': 'proibido'})
    pc.no_art.append({'poly': rect(x[0], R(Hh + hyp - Kc - 1.0), x[1], R(Hh + rlV)), 'motivo': 'coberto pela cumeeira do telhado da frente (só cor, sem logo/texto)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': rect(R(xcV - w / 2 - 2.5), R(ys - hs - 0.5), R(xcV + w / 2 + 2.5), R(Hh + rlV)), 'motivo': 'coberto pela lingueta da cumeeira (só cor, sem logo/texto)', 'tipo': 'evitar_texto'})
    pc.so_cor.append('CU')
    pc.so_cor_info = {'CU': {'cor_de': 'TEF', 'nota': 'cumeeira + lingueta: continuam a cor/fundo do telhado da frente; deitam por fora sobre o topo do telhado de trás; sem logo/texto'}}
    st.params['cumeeira'] = {'aba_mm': Kc, 'dobra_graus': R(2 * math.degrees(alpha)), 'lingueta_largura_mm': w, 'meio_vinco_mm': P1, 'ponta_mm': tip,
                             'fenda_da_cumeeira_mm': P1, 'fenda_largura_mm': R(2 * hs),
                             'nota': 'aba de cumeeira no telhado da frente (vinco de 2 x inclinação), deita por fora sobre o telhado de trás; lingueta central com meio vinco sobre a fenda e ponta de 6 mm que entra na fenda'}
    pc.checks += [('telhado da frente ate o vinco da cumeeira = raiz((L+t)^2/4 + h^2) + t', rlF, hyp + t, 0.01),
                  ('telhado de tras = raiz((L+t)^2/4 + h^2) - t/2', rlV, hyp - t / 2, 0.01),
                  ('fenda a P1 da cumeeira = meio vinco da lingueta', R(Hh + hyp - ys), P1, 0.01),
                  ('fenda = lingueta + 1 mm de cada lado', R(sl and (w + 2.0)), w + 2.0, 0.01)]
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
    # ---- janelas e porta (Frente: x[2]..x[3], de bot['F'] ate o beiral Hh; vista externa)
    xa, xb = x[2], x[3]; xc = R((xa + xb) / 2)
    ylow = R(bot['F'] + (f['Tk'] + 4.0 if fundo == 'encaixado' else 5.0))   # lingueta do fundo encaixado sobe Tk por dentro da Frente
    MV = 9.0                              # janela (+ 5 mm de acetato opcional) a >= 4 mm dos vincos
    door = None
    if porta == 'abre':
        wd = R(min(max(0.20 * Wc, 16.0), 40.0))
        yd0 = R(max(ylow, bot['F'] + 8.0))     # (banca corte r1) base da porta >= 8 mm do vinco do fundo
        yd1 = R(min(Hh - 10.0, yd0 + 1.75 * wd))
        assert yd1 - yd0 >= 1.25 * wd, 'porta: parede baixa demais para a porta (aumente A ou use porta=nao)'
        xd0, xd1 = R(xc - wd / 2), R(xc + wd / 2)
        ra = wd / 2; yk = R(yd1 - ra)
        arc = [(R(xc + ra * math.cos(math.pi - math.pi * k / 24)), R(yk + ra * math.sin(math.pi - math.pi * k / 24))) for k in range(25)]
        # (banca corte r1) gancho anti-rasgo R1,5 virado para FORA da porta nas 2 pontas do corte; (banca corte r2) contra-vinco comeca/termina 3 mm para dentro (folga 1,5 mm ate o gancho)
        rh = 1.5
        hk_top = [(R(xd0 - rh + rh * math.cos(math.pi * k / 8)), R(yk - rh * math.sin(math.pi * k / 8))) for k in range(8, -1, -1)]   # (xd0-2rh, yk) -> (xd0, yk) por baixo
        hk_bot = [(R(xd0 - rh + rh * math.cos(math.pi * k / 8)), R(yd0 + rh * math.sin(math.pi * k / 8))) for k in range(0, 9)]       # (xd0, yd0) -> (xd0-2rh, yd0) por cima
        path = hk_top[:-1] + arc + fillet([(xd1, yk), (xd1, yd0), (xd0, yd0)], {1: 1.0})[1:-1] + hk_bot
        pc.extra_cuts.append({'pts': path, 'closed': False, 'nome': 'porta (corte em 3 lados, ganchos anti-rasgo R1,5 nas pontas)'})
        pc.vincos_extra.append({'id': 'DPORTA', 'pts': [(xd0, R(yd0 + 3.0)), (xd0, R(yk - 3.0))], 'reverso': True,
                                'nota': 'dobradiça da porta: CONTRA-VINCO (dobra para o lado impresso), 3 mm para dentro das pontas do corte (folga >= 1,5 mm até os ganchos anti-rasgo); a porta abre para fora, para a esquerda'})
        dpoly = [(xd0, yd0), (xd1, yd0)] + arc[::-1][:]
        door = Polygon(dpoly).buffer(0)
        band = Polygon(dpoly).buffer(1.5).difference(Polygon(dpoly).buffer(-1.5))
        pc.no_art.append({'poly': [(R(a_), R(b_)) for a_, b_ in band.exterior.coords[:-1]], 'motivo': 'corte e dobradiça da porta (texto/logo não atravessa)', 'tipo': 'evitar_texto'})
        st.params['porta'] = {'poligono': [(R(a_), R(b_)) for a_, b_ in dpoly], 'dobradica': [(xd0, R(yd0 + 3.0)), (xd0, R(yk - 3.0))], 'largura_mm': wd, 'altura_mm': R(yd1 - yd0),
                              'nota': 'porta em arco na Frente: corte em 3 lados + contra-vinco à esquerda (abre para fora). Fechada NÃO fura o 3D; a arte pode desenhar a porta dentro do polígono. Abrir com a unha pela borda direita.' + (' Com fundo encaixado a porta começa acima da lingueta do fundo: sugerir na arte um degrau/varanda embaixo da porta.' if fundo == 'encaixado' else '')}
        st.params['vincos_reversos'] = {'ids': ['DPORTA'], 'nota': 'dobradiça da porta = contra-vinco (dobra para o lado impresso); no PDF/SVG o traçado é o mesmo azul, a ficha diz o sentido'}
        pc.checks += [('porta acima da lingueta/abas do fundo (mm)', min(yd0 - ylow, 0.0), 0.0, 0.01),
                      ('porta: topo a >= 10 mm do vinco do beiral', min(Hh - yd1, 10.0), 10.0, 0.01)]
        st.montagem.insert(1, 'Porta: dobrar a porta para FORA na dobradiça (contra-vinco à esquerda) e voltar; ela abre com a unha pela borda direita.')
    wins = []
    if janelas == 'sim':
        ww = R(min(max(0.17 * Wc, 16.0), 36.0)); hw = R(min(1.15 * ww, 0.36 * Hh))
        assert hw >= 14.0, 'janelas: parede baixa demais (A >= ~45 mm)'
        yw1 = R(Hh - max(MV + 1.0, 0.14 * Hh)); yw0 = R(yw1 - hw)
        assert yw0 >= ylow + 5.0, 'janelas: parede baixa demais para janelas acima da lingueta do fundo (aumente A ou use fundo automatico)'
        if door is not None:
            spans = [(xa + MV, xd0 - 6.0), (xd1 + 6.0, xb - MV)]
            assert spans[0][1] - spans[0][0] >= ww, 'janelas + porta: Frente estreita demais (aumente C ou use só janelas ou só porta)'
            cxs = [R((s0 + s1) / 2) for s0, s1 in spans]
        elif Wc / 2 - MV - 3.0 >= ww:
            cxs = [R(xa + Wc / 4 + 1.5), R(xb - Wc / 4 - 1.5)]
        else:
            cxs = [xc]
        bar = 3.0
        pw = R((ww - bar) / 2); ph = R((hw - bar) / 2)
        assert pw >= 6.0 and ph >= 6.0, 'janelas: vidros pequenos demais'
        for cx in cxs:
            x0w = R(cx - ww / 2)
            for i_ in range(2):
                for j_ in range(2):
                    pa_ = R(x0w + i_ * (pw + bar)); pb_ = R(yw0 + j_ * (ph + bar))
                    pane = rrect(pa_, pb_, R(pa_ + pw), R(pb_ + ph), 1.0)
                    pc.extra_cuts.append({'pts': pane, 'closed': True, 'nome': 'vidro da janela'})
                    pc.no_art.append({'poly': pane, 'motivo': 'janela (abertura; sangria entra 3 mm)', 'tipo': 'proibido', 'sangria_entra': True})
            wins.append(rect(x0w, yw0, R(x0w + ww), yw1))
        # olho de boi nos oitoes (triangulo das laterais): circulo no incentro, a >= 6 mm dos vincos das abas do oitao
        hg = hr - t; ri = Wl * hg / (Wl + 2 * math.hypot(Wl / 2, hg))
        rg = R(min(ri - 6.0, 14.0))
        gab = []
        if rg >= 5.0:
            for k in ('LE', 'LD'):
                xm, _ = ape[k]
                cg = circle(xm, R(Hs + ri), rg, 40)
                pc.extra_cuts.append({'pts': cg, 'closed': True, 'nome': 'olho de boi do oitão'})
                pc.no_art.append({'poly': cg, 'motivo': 'janela redonda do oitão (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
                gab.append(cg)
        st.params['janelas'] = {'frente': wins, 'vidros_mm': [pw, ph], 'travessa_mm': bar, 'oitao_diametro_mm': R(2 * rg) if gab else 0, 'olho_de_boi': bool(gab),
                                'nota': 'janelas vazadas com cruz (4 vidros, travessa de 3 mm) na Frente' + (' + olho de boi redondo em cada oitão' if gab else ' (olho de boi OMITIDO: oitão pequeno demais, diâmetro < 10 mm)') + '; furos dos painéis aparecem no 3D. Para alimentos sem embalagem: acetato PET 0,15-0,2 colado por dentro com 5 mm de sobra (não incluso).'}
        dmin = min(min(w_[0][0] - xa, xb - w_[1][0], Hh - w_[2][1]) for w_ in wins)
        pc.checks += [('janelas a >= 9 mm dos vincos da Frente (acetato 5 mm + 4)', min(dmin, MV), MV, 0.01),
                      ('janelas acima da lingueta/abas do fundo + 5 mm', min(yw0 - ylow - 5.0, 0.0), 0.0, 0.01)]
        st.montagem.insert(1, 'Janelas (opcional, para alimentos): colar acetato PET 0,15-0,2 mm por DENTRO da Frente, 5 mm maior que cada janela, antes de fechar o corpo; cola só na moldura.')

    # ---- (03/12 4h17) FITA: 2 furos no telhado de tras, logo abaixo da cumeeira, dos 2 lados da fenda (no por dentro)
    sa_, ca_ = math.sin(alpha), math.cos(alpha)
    Dfl = R(min(Df, (Wl / 2 - 3.5 - 10.0) / sa_))            # abas do oitao por baixo do telhado: x de 0 a Dfl em cada ponta
    zonas = [rect(x[0], R(Hh + hyp - Kc - 2.0), x[1], R(Hh + rlV)),                                   # faixa coberta pela cumeeira + 2 mm
             rect(R(xcV - w / 2 - 4.0), R(ys - hs - 3.0), R(xcV + w / 2 + 4.0), R(ys + hs + 3.0))]       # fenda da lingueta + 3 mm
    if fita == 'sim':
        rf = 2.25
        yf = R(Hh + hyp - Kc - 5.0)                           # centro: 2,75 mm abaixo da borda da cumeeira (furo livre, a cumeeira abre sem desatar)
        dxf = R(w / 2 + 1.0 + 3.0 + rf)                       # 3 mm entre o furo e a ponta da fenda
        furos_f = []
        for sg in (-1, 1):
            cf_ = circle(R(xcV + sg * dxf), yf, rf, 32)
            pc.extra_cuts.append({'pts': cf_, 'closed': True, 'nome': 'furo da fita'})
            pc.no_art.append({'poly': cf_, 'motivo': 'furo da fita (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
            furos_f.append(cf_)
            zonas.append(list(Polygon(cf_).buffer(2.0, 64).exterior.coords)[:-1])
        assert xcV - dxf - rf >= x[0] + Dfl + 1.5, 'fita: Frente estreita demais para os furos da fita (furo cairia sobre a aba do oitão; aumente C)'
        st.params['fita'] = {'furos': furos_f, 'diametro_mm': R(2 * rf), 'distancia_da_cumeeira_mm': R(Kc + 5.0), 'entre_furos_mm': R(2 * dxf),
                             'nota': 'fita 3 a 6 mm: cada ponta entra de fora para dentro por um furo do telhado de trás e leva um nó próprio por dentro (a fita não cruza sobre a fenda; antes de fechar); a cumeeira abre sem desatar. Pendurar só produto leve (até 150 g).'}
        pc.checks += [('furo da fita a >= 2,5 mm da borda da cumeeira', R(Kc + 5.0 - rf - Kc), 2.75, 0.01),
                      ('furo da fita a 3 mm da ponta da fenda', R(dxf - rf - (w / 2 + 1.0)), 3.0, 0.01)]
        st.montagem.append('Fita (pendurar), fita de 3 a 6 mm: passar cada ponta de fora para dentro por um furo do telhado de trás e dar UM NÓ EM CADA PONTA, junto do furo (a fita não cruza por dentro sobre a fenda). Fazer ANTES de baixar o telhado da frente. Até 150 g.')
    pch = None
    if chamine == 'sim':
        # tubo de 4 paredes (Wh = largura + t), base cortada na inclinacao alpha; abinhas de 5 mm dobradas para FORA colam no telhado de tras
        gh = 5.0; ta_ = math.tan(alpha)
        from shapely.ops import unary_union as _uu
        U_proib = _uu([Polygon(z_).buffer(0) for z_ in zonas])
        TEVr = sbox(x[0] + 2.0, Hh + 3.0, x[1] - 2.0, Hh + rlV).buffer(0.01, join_style=2)   # tolerancia de arredondamento (xL ja encosta em x1 - 2)
        ah0 = R(min(max(0.14 * C, 14.0), 28.0))
        pos = None
        for ah in [ah0] + [R(v_) for v_ in np.arange(ah0 - 1.0, 13.99, -1.0)] + ([14.0] if ah0 > 14.0 else []):   # (4h17) telhado curto: chamine mais fina (min 14)
            Wh = R(ah + t); lz = Wh / ca_                      # lz = comprimento da pegada ao longo do telhado
            xL = R(x[1] - 2.0 - gh - Wh)                       # ponta direita do telhado de tras (vista de tras)
            s0 = R(hyp - Kc - 2.0 - gh - lz)
            while s0 >= 3.0 + gh - 1e-9:
                ring = sbox(xL - gh, Hh + s0 - gh, xL + Wh + gh, Hh + s0 + lz + gh)
                if TEVr.contains(ring) and ring.buffer(-0.01).intersection(U_proib).is_empty:
                    pos = s0; break
                s0 = R(s0 - 0.5)
            if pos is not None: break
        assert pos is not None, 'chaminé: não cabe no telhado de trás (aumente L - a profundidade - ou C, ou use chamine=nao)'
        s0 = pos; su = s0 + lz
        rise = R(max(8.0, 0.35 * Wh))
        Hup = R((hyp - su) * sa_ + rise)                      # parede de cima: passa da cumeeira 'rise' mm (aparece de frente)
        Hlo = R(Hup + Wh * ta_)
        pch = Piece('chamine', 'Chaminé', 'Chimney')
        xs_ = [0.0, Wh, R(2 * Wh), R(3 * Wh), R(4 * Wh - t)]
        base = [lambda u: 0.0, lambda u: u * ta_, lambda u: Wh * ta_, lambda u: (Wh - u) * ta_]
        nmc = [('CB', 'Parede de baixo (beiral)', 'Lower wall (eave side)'), ('CL1', 'Lateral da chaminé', 'Chimney side'),
               ('CA', 'Parede de cima (cumeeira)', 'Upper wall (ridge side)'), ('CL2', 'Lateral da chaminé', 'Chimney side')]
        qq = {}
        for i, (cid, cpt, cen) in enumerate(nmc):
            xa_, xb_ = xs_[i], xs_[i + 1]
            ya_, yb_ = R(base[i](0.0)), R(base[i](xb_ - xa_))
            e_ = np.array([xb_ - xa_, yb_ - ya_]); e_ /= np.linalg.norm(e_)
            q0_ = (R(xa_ + 0.5 * e_[0]), R(ya_ + 0.5 * e_[1])); q1_ = (R(xb_ - 0.5 * e_[0]), R(yb_ - 0.5 * e_[1]))
            qq[cid] = (q0_, q1_, e_)
            pts_ = [(xa_, ya_), q0_, q1_, (xb_, yb_), (xb_, Hlo), (xa_, Hlo)]     # pontas da abinha como vertices (borda comum exata)
            par_ = None if i == 0 else nmc[i - 1][0]
            ax_ = None if i == 0 else [(xa_, ya_), (xa_, Hlo)]
            pch.add(cid, cpt, cen, 'face', pts_, par_, ax_, 90)
        # aba de cola do tubo (esquerda da parede de baixo -> por dentro da lateral 2)
        Gc = R(max(7.0, min(10.0, 0.5 * ah))); ych = 2.0
        gpc = [(0.0, 1.5), (-Gc, R(1.5 + Gc * ta_ + 1.0)), (-Gc, R(Hlo - 1.0 - ych)), (0.0, R(Hlo - 1.0))]   # borda de baixo acompanha o telhado (+1 mm)
        pch.add('CCOLA', 'Aba de cola', 'Glue flap', 'glue', gpc, 'CB', [(0.0, 1.5), (0.0, R(Hlo - 1.0))], 90)
        gcc = cola_recuada(gpc, [(0.0, 1.5), (0.0, R(Hlo - 1.0))])
        pch.glue.append({'panel': 'CCOLA', 'target': 'CL2', 'poly': gcc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da lateral 2 (fecha o tubo)'})
        pch.no_art.append({'poly': gcc, 'motivo': 'cola', 'tipo': 'proibido'})
        # abinhas da base (dobram para FORA e colam no telhado): angulo = 90 - alpha (baixo), 90 (laterais), 90 + alpha (cima)
        angs = [-(90 - math.degrees(alpha)), -90.0, -(90 + math.degrees(alpha)), -90.0]
        for i, (cid, _, _) in enumerate(nmc):
            q0t, q1t, e = qq[cid]; nrm = np.array([e[1], -e[0]])     # normal para baixo (fora da parede)
            q0, q1 = np.array(q0t), np.array(q1t)
            tab_ = [q0t, q1t, tuple(q1 - e * gh + nrm * gh), tuple(q0 + e * gh + nrm * gh)]
            tab_ = [q0t, q1t] + [(R(a_), R(b_)) for a_, b_ in tab_[2:]]
            tid = 'AB' + cid
            pab = pch.add(tid, 'Abinha da base', 'Base tab', 'glue', tab_, cid, [tab_[0], tab_[1]], R(angs[i]))
            pab.reverso = True                                # (banca vinco r1) dobra para o lado impresso = CONTRA-VINCO
            pch.glue.append({'panel': tid, 'target': 'TEV', 'peca_alvo': 'caixa', 'poly': tab_, 'lado': 'verso',
                             'nota': 'cola no VERSO (sem impressão) da abinha; gruda no telhado de trás da casinha, na área marcada "recebe cola"'})
            pch.so_cor.append(tid)
        pch.so_cor_info = {('AB' + c[0]): {'nota': 'abinha da base: fica por cima do telhado de trás (visível) - usar a cor do telhado de trás (TEV da peça caixa)'} for c in nmc}
        pch.vincos_extra = []
        # pegada no telhado de tras (faca da casinha) + area que recebe cola
        peg = rect(xL, R(Hh + s0), R(xL + Wh), R(Hh + su))
        anel = rect(R(xL - gh), R(Hh + s0 - gh), R(xL + Wh + gh), R(Hh + su + gh))
        # (banca arte r1) pegada REAL das 4 abinhas no telhado (trapezios de 45 graus), recuada 0,75 mm: so ali fica sem tinta/verniz
        y0_, y1_ = Hh + s0, Hh + su; xr_ = xL + Wh
        tabs_t = [[(xL + 0.5, y0_), (xr_ - 0.5, y0_), (xr_ - 0.5 - gh, y0_ - gh), (xL + 0.5 + gh, y0_ - gh)],
                  [(xL + 0.5, y1_), (xr_ - 0.5, y1_), (xr_ - 0.5 - gh, y1_ + gh), (xL + 0.5 + gh, y1_ + gh)],
                  [(xr_, y0_ + 0.5), (xr_, y1_ - 0.5), (xr_ + gh, y1_ - 0.5 - gh), (xr_ + gh, y0_ + 0.5 + gh)],
                  [(xL, y0_ + 0.5), (xL, y1_ - 0.5), (xL - gh, y1_ - 0.5 - gh), (xL - gh, y0_ + 0.5 + gh)]]
        cola_t = []
        for tq in tabs_t:
            gq = Polygon(tq).buffer(-0.75, join_style=2)
            cola_t.append([(R(a_), R(b_)) for a_, b_ in gq.exterior.coords[:-1]])
            pc.no_art.append({'poly': cola_t[-1], 'motivo': 'chaminé: recebe a cola da abinha (sem tinta nem verniz)', 'tipo': 'proibido'})
            pc.glue.append({'panel': 'TEV', 'target': 'TEV', 'poly': cola_t[-1], 'lado': 'verso', 'marca': True,
                            'nota': 'MARCA (não impressa): onde cola a abinha da chaminé no telhado de trás'})
        pc.no_art.append({'poly': peg, 'motivo': 'chaminé: fica coberto pela chaminé (só cor, sem logo/texto)', 'tipo': 'evitar_texto'})
        st.params['chamine'] = {'pegada_no_telhado': peg, 'area_cola': cola_t, 'contorno_com_abinhas': anel, 'lado_mm': ah, 'altura_baixo_mm': Hlo, 'altura_cima_mm': Hup,
                                'acima_da_cumeeira_mm': rise, 'distancia_do_beiral_mm': R(s0), 'x_no_telhado_mm': R(xL - x[0]),
                                'nota': 'peça 2 (chamine): tubo colado de 4 paredes, base cortada na inclinação do telhado; as 4 abinhas da base dobram para fora e colam no telhado de trás (TEV) dentro de area_cola (4 polígonos = abinhas recuadas 0,75 mm; o resto do anel recebe tinta). Passa %g mm acima da cumeeira (aparece de frente).' % rise}
        st.posicao_pecas = {'referencia': 'caixa montada da peça caixa: Verso em z = 0, x de 0 a C+t ao longo do beiral (como o Verso na faca), y para cima, telhado de trás sobe para -z',
                            'chamine': {'origem_pre': [R(xL), R(Hh + s0 * sa_), R(-s0 * ca_)],
                                        'nota': 'ponto (0,0) da faca da chaminé (canto de baixo-esquerdo da parede de baixo CB) vai para "origem"; CB no plano z = origem_z (lado impresso para +z, de costas para a casinha), x da chaminé = x da casinha, y para cima; CL1 em x = origem_x + %g, CA em z = origem_z - %g, CL2 em x = origem_x' % (Wh, Wh)}}
        # teste 3D da chamine: planos (n para fora), tubo + plano do telhado
        pch.box = {'bbox': (0, Wh, 0, Hlo, -Wh, 0), 'faces': [],
                   'planos3d': {'CB': ((0, 0, 1.0), 0.0), 'CA': ((0, 0, -1.0), Wh), 'CL1': ((1.0, 0, 0), Wh), 'CL2': ((-1.0, 0, 0), 0.0),
                                'TELHADO': ((0.0, R(-ca_, ), R(-sa_)), 0.0), 'TOPO': ((0, 1.0, 0), Hlo)},
                   'faces3d': {'CB': [(0, 0, 0), (Wh, 0, 0), (Wh, Hlo, 0), (0, Hlo, 0)],
                               'CL1': [(Wh, 0, 0), (Wh, R(Wh * ta_), -Wh), (Wh, Hlo, -Wh), (Wh, Hlo, 0)],
                               'CA': [(Wh, R(Wh * ta_), -Wh), (0, R(Wh * ta_), -Wh), (0, Hlo, -Wh), (Wh, Hlo, -Wh)],
                               'CL2': [(0, 0, 0), (0, R(Wh * ta_), -Wh), (0, Hlo, -Wh), (0, Hlo, 0)]},
                   'fora_ok': tuple('AB' + c[0] for c in nmc)}
        for cid, cpt, _ in nmc:
            pch.art.append({'panel': cid, 'up3d': (0, 1, 0), 'principal': False, 'nota': 'chaminé (%s): tijolinhos/cor; topo aberto' % cpt.lower()})
        pch.checks += [('chamine: parede de baixo - parede de cima = lado x tg(inclinacao)', R(Hlo - Hup), Wh * ta_, 0.02),
                       ('chamine passa da cumeeira (mm)', R(Hup - (hyp - su) * sa_), rise, 0.02),
                       ('chamine: abinhas fora da faixa da cumeeira/fenda/furos', anel and Polygon(anel).buffer(-0.01).intersection(U_proib).is_empty, True, 0)]
        pch.cotas_h = [(-Gc, 0, '%g' % Gc), (0, Wh, '%g' % Wh), (Wh, 2 * Wh, '%g' % Wh), (2 * Wh, 3 * Wh, '%g' % Wh), (3 * Wh, xs_[4], '%g' % R(xs_[4] - 3 * Wh))]
        pch.cotas_v = [(0, Hlo, '%.1f' % Hlo)]
        st.camada_vinco_reverso = True
        st.montagem.insert(1, 'Chaminé (peça 2), ANTES de fechar o corpo, com a casinha aberta sobre a mesa: colar a aba de cola por dentro da lateral (tubo); dobrar as 4 abinhas da base para FORA (contra-vinco; a de cima abre %g graus); passar cola por baixo delas e colar no telhado de trás, nas 4 marcas (a parede mais alta fica do lado do beiral). Pressionar 1 min.' % R(90 + math.degrees(alpha)))
    # ---- caixa montada (referencial da faca: Verso em z = 0, caixa atras) - igual a E0038
    zr = -Wl / 2; yr = Hh + hr
    pl = {'V': ((0, 0, 1.0), 0.0), 'F': ((0, 0, -1.0), Wl), 'LE': ((1.0, 0, 0), Wc), 'LD': ((-1.0, 0, 0), 0.0), 'B': ((0, -1.0, 0), 0.0)}
    nV = (0.0, math.cos(alpha), math.sin(alpha)); nF = (0.0, math.cos(alpha), -math.sin(alpha))
    pl['TV'] = (nV, R(nV[1] * Hh))
    pl['TF'] = (nF, R(nF[1] * Hh + nF[2] * (-Wl)))
    uV = np.array([0.0, hr, -Wl / 2]) / hyp                              # ao longo do telhado de tras, do beiral para a cumeeira
    pS = np.array([0.0, Hh, 0.0]) + uV * (hyp - P1)
    pc.box = {'bbox': (0, Wc, 0, R(yr + 2), -Wl, 0), 'faces': [],
              'planos3d': {k: (tuple(R(c) for c in n), R(d)) for k, (n, d) in pl.items()},
              'planos_extra3d': {'PONTA_LINGUETA': (tuple(R(c) for c in uV), R(float(uV @ pS)))},
              'faces3d': {'V': [(0, 0, 0), (Wc, 0, 0), (Wc, Hh, 0), (0, Hh, 0)],
                          'F': [(0, 0, -Wl), (Wc, 0, -Wl), (Wc, Hh, -Wl), (0, Hh, -Wl)],
                          'LE': [(Wc, 0, 0), (Wc, 0, -Wl), (Wc, Hh, -Wl), (Wc, yr, zr), (Wc, Hh, 0)],
                          'LD': [(0, 0, 0), (0, 0, -Wl), (0, Hh, -Wl), (0, yr, zr), (0, Hh, 0)],
                          'B': [(0, 0, 0), (Wc, 0, 0), (Wc, 0, -Wl), (0, 0, -Wl)],
                          'TV': [(0, Hh, 0), (Wc, Hh, 0), (Wc, yr, zr), (0, yr, zr)],
                          'TF': [(0, Hh, -Wl), (Wc, Hh, -Wl), (Wc, yr, zr), (0, yr, zr)]}}
    # ---- arte (caixa DE PE: para cima = +y; telhados: para cima = em direcao a cumeeira)
    com_vaos = janelas != 'nao' or porta != 'nao'
    for k in ('F', 'V', 'LE', 'LD'):
        a_ = {'panel': k, 'up3d': (0, 1, 0), 'principal': (k == 'F' and not com_vaos)}
        if k == 'F' and com_vaos:
            a_['nota'] = 'Frente com %s: desenhar a fachada (porta/janelas) em volta dos vãos; logo principal no telhado da frente' % ('porta e janelas' if (janelas != 'nao' and porta != 'nao') else 'porta' if porta != 'nao' else 'janelas')
        if k in ('LE', 'LD'):
            a_['nota'] = 'oitão (lateral com triângulo)' + (': olho de boi no meio do triângulo' if janelas != 'nao' else '')
        pc.art.append(a_)
    pc.art.append({'panel': 'TEF', 'up3d': (0, 1, 0), 'principal': com_vaos,
                   'nota': 'telhado da frente: para cima = em direção à cumeeira' + ('; face principal da logo (a Frente tem vãos)' if com_vaos else '; 2a área de logo sugerida (bem visível de frente e de cima)')})
    pc.art.append({'panel': 'TEV', 'up3d': (0, 1, 0), 'nota': 'telhado de trás: a faixa junto da cumeeira fica coberta pela cumeeira/lingueta (só cor)'})
    if com_vaos:
        lw = R(min(Wc - 12.0, 0.8 * Wc)); ly0 = R(Hh + 6.0); ly1 = R(Hh + rlF - 6.0)
        pc.art[-2]['area_logo'] = rect(R(xc - lw / 2), ly0, R(xc + lw / 2), ly1)
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('oitao 1t abaixo do vinco do telhado', Hh - Hs, t, 0.001),
                  ('cumeeira dobra 2 x inclinacao do telhado (graus)', pc.panels['CU'].angle, 2 * math.degrees(alpha), 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % R(x[4] - x[3]))]
    pc.cotas_v = [(-hbot, 0, '%.1f' % hbot), (0, Hh, '%.1f' % Hh), (Hh, Hh + rlF, '%.1f' % rlF), (Hh + rlF, Hh + rlF + Plg, '%.1f' % Plg)]
    Px, Py = pc.bounds()[2] - pc.bounds()[0], pc.bounds()[3] - pc.bounds()[1]
    st.params['folha_minima_mm'] = [R(Px + 10), R(Py + 10)]
    assert max(Px, Py) <= 1010 and min(Px, Py) <= 710, 'planificado passa da folha 72 x 102: diminua as medidas'
    st.params['ficha_faca'] = 'vinco 2 pt; fibra paralela ao beiral (horizontal); cumeeira: vinco normal de %g graus, pré-dobrar; LP: MEIO VINCO (régua 0,1-0,2 mm mais baixa ou 1 pt), tracejado curto; fenda 2 mm pontas R1' % R(2 * math.degrees(alpha)) + ('; porta: corte em 3 lados + CONTRA-VINCO (dobradiça para o lado impresso)' if porta != 'nao' else '') + ('; janelas: vidros com cantos R1, travessa 3 mm' if janelas != 'nao' else '')
    if fita == 'sim':
        st.params['ficha_faca'] += '; furos da fita Ø4,5: VAZADOR tubular com saída de refugo (não régua curvada)'
    if pch is not None:
        st.params['ficha_faca'] += '; chaminé: vinco 2 pt; abinhas da base = CONTRA-VINCO (friso para o lado impresso), pré-dobrar a de cima a %g graus' % R(90 + math.degrees(alpha))
    st.pieces.append(pc)
    if pch is not None:
        st.pieces.append(pch)
        Pw = Px + 34 + (pch.bounds()[2] - pch.bounds()[0]); Ph = max(Py, pch.bounds()[3] - pch.bounds()[1])
        assert max(Pw, Ph) <= 1010 and min(Pw, Ph) <= 710, 'planificado (casinha + chaminé) passa da folha 72 x 102: diminua as medidas'
        st.params['folha_minima_mm'] = [R(Pw + 10), R(Ph + 10)]
    _lay = st.layout

    def _layout(gap=34):   # (banca arte r1) poligonos de params (porta/janelas) acompanham a faca no layout (mesmo referencial da arte/SVG)
        b0 = pc.bounds(); _lay(gap); b1 = pc.bounds()
        dx, dy = b1[0] - b0[0], b1[1] - b0[1]
        mv = lambda pts: [(R(a_ + dx), R(b_ + dy)) for a_, b_ in pts]
        if 'porta' in st.params:
            st.params['porta']['poligono'] = mv(st.params['porta']['poligono']); st.params['porta']['dobradica'] = mv(st.params['porta']['dobradica'])
        if 'janelas' in st.params:
            st.params['janelas']['frente'] = [mv(w_) for w_ in st.params['janelas']['frente']]
        if 'fita' in st.params:
            st.params['fita']['furos'] = [mv(w_) for w_ in st.params['fita']['furos']]
        if 'chamine' in st.params:
            cp_ = st.params['chamine']
            cp_['pegada_no_telhado'] = mv(cp_['pegada_no_telhado']); cp_['contorno_com_abinhas'] = mv(cp_['contorno_com_abinhas'])
            cp_['area_cola'] = [mv(q_) for q_ in cp_['area_cola']]
            # (banca arte r1) ancora explicita: translacao pronta das coordenadas da faca da chamine (JSON) para o 3D da casinha (JSON)
            o_ = st.posicao_pecas['chamine']['origem_pre']
            ox, oy, oz = R(o_[0] + dx), R(o_[1] + dy), o_[2]
            cb0 = pch.panels['CB'].pts[0]
            st.posicao_pecas['chamine'] = {'ancora_na_faca_chamine': [cb0[0], cb0[1]], 'origem_na_caixa': [ox, oy, oz],
                                           'translacao': [R(ox - cb0[0]), R(oy - cb0[1]), oz],
                                           'nota': 'dobrar a chaminé pelo JSON (CB fica no plano z = 0, lado impresso +z) e somar "translacao" a todos os pontos: cai no lugar certo do 3D da casinha (mesmo referencial do 3D da peça caixa do JSON, Verso em z = 0, telhado de trás subindo para -z). A âncora é o canto de baixo-esquerdo da parede CB; vai para origem_na_caixa. CL1 em x = origem + %g, CA em z = origem - %g, CL2 em x = origem (lado da chaminé + t).' % (Wh, Wh)}
            st.posicao_pecas['referencia'] = 'mesmo referencial do 3D da peça caixa no JSON (o de caixa_montada_bbox/planos, depois do layout): Verso no plano z = 0 com x e y iguais aos da faca, beiral do Verso em y = %g, telhado de trás subindo para -z' % R(Hh + dy)
    st.layout = _layout
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
