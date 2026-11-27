# -*- coding: utf-8 -*-
"""E0044 - Caixa flip-top (tampa articulada no Verso, tipo maco) com colarinho interno. Cartao.
Corpo de 4 paineis colado com topo e fundo de abas coladas (ECMA A40, como a E0017); um CORTE atravessa Frente e laterais
(reto na Frente, inclinado nas laterais) e no Verso vira VINCO = dobradica. O colarinho (2a peca, Frente + 2 laterais)
e colado por dentro da parte de baixo e sobe acima do corte: segura a tampa fechada por atrito e tem recorte de dedo.
Uso: cartas, cha, incenso, cosmeticos, lembrancas, giz, cigarrilha, doces finos. C x L x A = medida interna.
Uso: python E0044_caixa_flip_top.py C L A [t] [--var tampa=auto|mm]   (tampa = altura da tampa na Frente)"""
from shapely.geometry import Polygon as _Pg, LineString as _Ls
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import cola_recuada, recorte_meia_lua, medidas_tubo

CODE, SLUG = 'E0044', 'caixa_flip_top'
SIZES = [(60, 25, 90), (90, 30, 130), (120, 45, 170)]


def _fecho(pc, xs, Wc, Wl, t, yF, dr, suf, up, ids):
    """Abas coladas (seal end) como a E0017, com os ids dos paineis do corpo (V, LE, F, LD) passados em 'ids'."""
    Y = lambda y0, v: R(y0 + dr * v)
    yV = R(yF - dr * t); yD = R(yF - dr * 2 * t)
    nome = ('topo', 'top') if dr > 0 else ('fundo', 'bottom')
    Lo = R(Wl - 0.5)
    xa, xb = xs[2], xs[3]
    po = fillet([(xa, Y(yF, 0)), (xb, Y(yF, 0)), (xb, Y(yF, Lo)), (xa, Y(yF, Lo))], {2: 2.0, 3: 2.0})
    pc.add('AE' + suf, 'Aba externa do ' + nome[0], 'Outer ' + nome[1] + ' flap', 'face', po, ids['F'], [(xa, yF), (xb, yF)], 90,
           cover=rect(xa, Y(yF, 0), xb, Y(yF, Lo)))
    Li = R(Wl - 2 * t - 1.0)
    va, vb = R(xs[0] + 1.0), R(xs[1] - 1.0)
    pi = fillet([(va, Y(yV, 0)), (vb, Y(yV, 0)), (vb, Y(yV, Li)), (va, Y(yV, Li))], {2: 2.0, 3: 2.0})
    pc.add('AI' + suf, 'Aba interna do ' + nome[0], 'Inner ' + nome[1] + ' flap', 'flap', pi, ids['V'], [(va, yV), (vb, yV)], 90)
    m = 3.0
    gpoly = rect(va + m, min(Y(yV, 2.0 + t), Y(yV, Li - m)), vb - m, max(Y(yV, 2.0 + t), Y(yV, Li - m)))
    pc.glue.append({'panel': 'AI' + suf, 'target': 'AE' + suf, 'poly': gpoly, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba interna, sem verniz; a aba externa gruda por cima'})
    pc.no_art.append({'poly': gpoly, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': pi, 'motivo': 'aba interna (escondida sob a aba externa)', 'tipo': 'escondido_aceita_sangria'})
    Dd = R(min(Wc / 2 - 2.0, 0.9 * Wl, 60.0))
    for sid, xl, xr in (('LE', xs[1], xs[2]), ('LD', xs[3], xs[4])):
        a, b = R(xl + 1.5), R(xr - 1.5)
        c = R(min(0.3 * (b - a), Dd - 2.0, 10.0))
        pd = fillet([(a, Y(yD, 0)), (b, Y(yD, 0)), (b - c, Y(yD, Dd)), (a + c, Y(yD, Dd))], {2: 2.0, 3: 2.0})
        pc.add('AP' + suf + sid, 'Aba de po', 'Dust flap', 'dust', pd, ids[sid], [(a, yD), (b, yD)], 90)
        pc.no_art.append({'poly': pd, 'motivo': 'aba escondida (sob as abas maiores)', 'tipo': 'escondido_aceita_sangria'})
    pc.art.append({'panel': 'AE' + suf, 'up3d': up, 'nota': ('face do topo (tampa): de pe para quem olha a Frente' if dr > 0 else 'face do fundo') + '; espaco curto'})
    return {'Lo': Lo, 'Li': Li, 'Dd': Dd}


def build(C, L, A, t=0.4, tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 35 <= C <= 200 and 15 <= L <= 100 and 50 <= A <= 260 and L <= C, 'C 35 a 200, L 15 a 100 (L <= C), A 50 a 260 mm'
    Hh = R(A + 5 * t)                                    # Frente vinco a vinco (Lateral = A + t), como a E0017
    hf = R(min(max(0.30 * A, 18.0), 0.45 * A, 70.0)) if tampa == 'auto' else R(float(tampa))
    assert 15 <= hf <= 0.5 * A, 'tampa (altura na Frente) entre 15 mm e A/2'
    hb = R(max(10.0, 0.62 * hf))                         # altura da tampa no Verso (dobradica mais alta que o corte da Frente)
    yf = R(Hh - hf); yh = R(Hh - hb)
    st = Structure(CODE, SLUG, 'Caixa flip-top (tampa articulada com colarinho)', 'Flip-top box (hinged lid with inner collar)', 'Tampa encaixada',
                   'flip-top / hinged lid (corpo ECMA A40 de abas coladas + colarinho interno)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (colarinho no mesmo cartao)', {'tampa': tampa},
                   ['Fibra do cartao na horizontal. Vincar todas as linhas azuis. A linha vermelha que cruza a Frente e as laterais e CORTE (separa a tampa); no Verso ela vira vinco = dobradica.',
                    'Colarinho: dobrar as 2 laterais a 90 graus (cola so na frente do colarinho, area verde, lado impresso).',
                    'Corpo: passar cola nas 2 abas de cola (verde) e fechar o tubo: cada aba gruda por dentro da Lateral direita (a de baixo na parte de baixo, a de cima na tampa). Deixar secar achatado.',
                    'Fundo: dobrar as 2 abas de po, a aba interna (do Verso), passar cola na area verde e baixar a aba externa (da Frente). Segurar 30 s.',
                    'Abrir a tampa (gira no vinco do Verso; a ponte de 0,8 mm no fim do corte rompe nessa hora). Passar cola na frente do colarinho, descer o colarinho afastado da Frente ate encostar no fundo e so entao apertar contra a Frente (recorte de dedo para cima). Hot-melt ou cola rapida.',
                    'Colocar o produto. Topo da tampa: abas de po, aba interna, cola e aba externa (a tampa fica como uma "tampinha" fechada).',
                    'Fechar: a tampa desce por fora do colarinho e fica presa por atrito. Para abrir, empurrar a borda da tampa para cima pela meia-lua de polegar da Frente. O recorte do colarinho serve para tirar o produto.',
                    'Grafica: a dobradica (VINCO REVERSO) tem o friso do lado impresso (contra-faca invertida nesse vinco).'])
    # ================= peca 1: corpo =================
    pc = Piece('caixa', 'Caixa', 'Box')
    Wc, Wl, G = medidas_tubo(C, L, t)
    x = [0.0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
    bV, bF, bS = R(t), 0.0, R(2 * t)                     # fundo: Verso 1t, Frente 0, laterais 2t (E0017)
    tV, tF, tS = R(Hh - t), Hh, R(Hh - 2 * t)
    sl = lambda xa, ya, xb, yb, xx: R(ya + (yb - ya) * (xx - xa) / (xb - xa))
    # parte de baixo (corpo)
    pc.add('V', 'Verso', 'Back', 'face', rect(x[0], bV, x[1], yh))
    pc.add('LE', 'Lateral esquerda', 'Left side', 'face', [(x[1], bS), (x[2], bS), (x[2], yf), (x[1], yh)], 'V', [(x[1], bS), (x[1], yh)], 90)
    rp = R(min(8.0, 0.12 * Wc + 2, 0.25 * hf))           # (banca) meia-lua de polegar na Frente, logo abaixo do corte: levanta a tampa
    pc.add('F', 'Frente', 'Front', 'face', rect(x[2], bF, x[3], yf), 'LE', [(x[2], bS), (x[2], yf)], 90)
    # a meia-lua encosta no corte da tampa: vira corte ABERTO (arco com quinas R2) e a pecinha cai (o painel continua inteiro no 3D)
    _rec = _Pg(recorte_meia_lua(rect(x[2], bF, x[3], yf), R((x[2] + x[3]) / 2), yf, rp))
    _notch = _Pg(rect(x[2], bF, x[3], yf)).difference(_rec)
    _notch = max(getattr(_notch, 'geoms', [_notch]), key=lambda g_: g_.area)
    _arc = _notch.exterior.difference(_Ls([(x[2] - 1, yf), (x[3] + 1, yf)]).buffer(0.005))
    if _arc.geom_type == 'MultiLineString':
        from shapely.ops import linemerge as _lm
        _arc = _lm(_arc)
    _ac = [(R(a_), R(b_)) for a_, b_ in _arc.coords]; _ac[0] = (_ac[0][0], yf); _ac[-1] = (_ac[-1][0], yf)
    pc.extra_cuts.append({'pts': _ac, 'closed': False, 'nome': 'meia-lua de polegar'})
    import math as _m2
    pc.no_art.append({'poly': [(R((x[2] + x[3]) / 2 + (rp + 0.5) * _m2.cos(-k * _m2.pi / 20)), R(yf + (rp + 0.5) * _m2.sin(-k * _m2.pi / 20))) for k in range(21)],   # (banca arte) so a metade da Frente (a tampa continua inteira)
                      'motivo': 'recorte de polegar', 'tipo': 'proibido'})
    pc.add('LD', 'Lateral direita', 'Right side', 'face', [(x[3], bS), (x[4], bS), (x[4], yh), (x[3], yf)], 'F', [(x[3], bS), (x[3], yf)], 90)
    # tampa (gira na dobradica do Verso; fechada = 0 grau)
    pc.add('VT', 'Verso da tampa', 'Lid back', 'face', rect(x[0], yh, x[1], tV), 'V', [(x[0], yh), (x[1], yh)], 0.0)
    pc.panels['VT'].reverso = True                       # (banca vinco) a tampa abre para tras: lado impresso por dentro da dobra
    # (banca corte) o corte da tampa para 0,8 mm antes do vinco da dobradica: ponte que rompe na 1a abertura (nao rasga o Verso)
    pc.vincos_extra.append({'id': 'PONTE', 'pts': [(x[1], yh), (R(x[1] + 0.8 * (x[2] - x[1]) / ((x[2] - x[1]) ** 2 + (yh - yf) ** 2) ** 0.5), R(yh - 0.8 * (yh - yf) / ((x[2] - x[1]) ** 2 + (yh - yf) ** 2) ** 0.5))],
                            'ponte': True, 'nota': 'PONTE de 0,8 mm sem corte e sem vinco (nick) no fim do corte da tampa; rompe na primeira abertura'})
    pc.add('LET', 'Lateral esquerda da tampa', 'Lid left side', 'face', [(x[1], yh), (x[2], yf), (x[2], tS), (x[1], tS)], 'VT', [(x[1], yh), (x[1], tS)], 90)
    pc.add('FT', 'Frente da tampa', 'Lid front', 'face', rect(x[2], yf, x[3], tF), 'LET', [(x[2], yf), (x[2], tS)], 90)
    pc.add('LDT', 'Lateral direita da tampa', 'Lid right side', 'face', [(x[3], yf), (x[4], yh), (x[4], tS), (x[3], tS)], 'FT', [(x[3], yf), (x[3], tS)], 90)
    # abas de cola (uma no corpo, uma na tampa), separadas por cunha em V no nivel da dobradica
    dW = R(max(3.0, 0.27 * G, G * (yh - yf) / (Wl - t) + 1.5))   # a aba de baixo fica TODA sob a Lateral direita de baixo (nunca cola a tampa)
    ch = R(min(4.0, G * 0.3))
    yb = R(bS + 1.0); yt = R(tS - 1.0)
    # (banca vinco/corte) a aba da tampa tem borda de baixo RETA em yh; o V fica so na aba de baixo, com apice arredondado R1
    # recuado 1,5 mm para dentro (as 2 abas ficam unidas nesse 1,5 mm, que dobra junto com a dobradica)
    import math as _m
    arc = [(R(-1.8 + _m.cos(a_)), R(yh + _m.sin(a_))) for a_ in [-_m.pi / 2 + k_ * _m.pi / 16 for k_ in range(9)]]
    g1 = [(0.0, yb), (-G, R(yb + ch)), (-G, R(yh - dW))] + arc + [(0.0, yh)]
    g2 = [(0.0, yh), (-0.8, yh), (-G, yh), (-G, R(yt - ch)), (0.0, yt)]
    ax1 = [(0.0, yb), (0.0, yh)]; ax2 = [(0.0, yh), (0.0, yt)]
    pc.vincos_extra.append({'id': 'PONTE_ABA', 'pts': [(-0.8, yh), (0.0, yh)], 'ponte': True,
                            'nota': 'PONTE de 0,8 mm (nick) unindo as 2 abas de cola; rompe por cisalhamento na primeira abertura'})
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', g1, 'V', ax1, 90)
    pc.add('COLAT', 'Aba de cola da tampa', 'Lid glue flap', 'glue', [p_ for i_, p_ in enumerate(g2) if i_ != 1], 'VT', ax2, 90)
    # area de cola = aba recuada 2 mm do vinco E 2 mm da linha de corte da Lateral direita (rebatida na aba)
    for gid, gp, ax, tgt in (('COLA', g1, ax1, 'LD'), ('COLAT', g2, ax2, 'LDT')):
        alvo = _Pg([(R(px - x[4]), py) for px, py in pc.panels[tgt].pts]).buffer(-2.0, join_style=2)
        gc = _Pg(cola_recuada(gp, ax)).intersection(alvo).buffer(0)
        if gc.geom_type != 'Polygon': gc = max(gc.geoms, key=lambda q: q.area)
        gcp = [(R(a), R(b)) for a, b in gc.exterior.coords[:-1]]
        pc.glue.append({'panel': gid, 'target': tgt, 'poly': gcp, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba; gruda por dentro da %s (2 mm longe do corte da tampa)' % pc.panels[tgt].pt})
        pc.no_art.append({'poly': gcp, 'motivo': 'cola', 'tipo': 'proibido'})
    # topo (fica na tampa) e fundo (no corpo): abas coladas
    f = _fecho(pc, x, Wc, Wl, t, Hh, +1, '1', (0, 0, 1), {'V': 'VT', 'F': 'FT', 'LE': 'LET', 'LD': 'LDT'})
    _fecho(pc, x, Wc, Wl, t, 0.0, -1, '2', (0, 0, -1), {'V': 'V', 'F': 'F', 'LE': 'LE', 'LD': 'LD'})
    # arte: faixa de 1,5 mm de cada lado do corte da tampa = so cor (o corte pode variar 0,5 mm na grafica)
    cut_line = _Ls([(x[1], yh), (x[2], yf), (x[3], yf), (x[4], yh)]).buffer(1.5, cap_style=2)
    pc.no_art.append({'poly': [(R(a), R(b)) for a, b in cut_line.exterior.coords[:-1]], 'motivo': 'linha de abertura da tampa (sem texto em cima do corte)', 'tipo': 'evitar_texto'})
    for k in ('F', 'FT', 'V', 'VT', 'LE', 'LET', 'LD', 'LDT'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F',
                       'nota': {'F': 'face principal: logo abaixo do corte da tampa', 'FT': 'frente da tampa: marca curta / "abra aqui"'}.get(k, '')})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco da Frente = A + 5t (Lateral = A + t)', Hh, A + 5 * t, 0.01))
    pc.checks.append(('tampa na Frente = hf', Hh - yf, hf, 0.01))
    pc.checks.append(('dobradica no Verso acima do corte da Frente (hb < hf)', yh - yf, hf - hb, 0.01))
    pc.checks.append(('aba de cola de baixo sob a Lateral direita (cunha >= inclinacao do corte)', min(dW / G, 99), max(dW / G, (yh - yf) / (Wl - t)), 1.0))
    pc.checks.append(('altura planificada = A + 5t + 2 x aba externa', pc.bounds()[3] - pc.bounds()[1], Hh + 2 * f['Lo'], 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % R(x[4] - x[3]))]
    pc.cotas_v = [(-f['Lo'], 0, '%g' % f['Lo']), (0, yf, '%g' % yf), (yf, Hh, '%g' % hf), (Hh, Hh + f['Lo'], '%g' % f['Lo'])]
    st.pieces.append(pc)
    # ================= peca 2: colarinho =================
    cc = Piece('colarinho', 'Colarinho', 'Inner collar')
    Wf = R(C - 0.5 - 2 * t)                              # por fora = C - 0,5 - t: a aba de cola (t) esta por dentro da Lateral direita (banca corte)
    Ls = R(L - t - 1.0)                                  # laterais param 1 mm antes do Verso
    piso = R(3 * t)                                      # fundo colado: 3 camadas (aba de po + interna + externa)
    hcorte = R(yf - piso)                                # altura do colarinho ate o corte da Frente
    p = R(min(0.55 * hf, hf - 3 * t - 3.0, (hf - hb) + 2.0))   # (banca vinco) topo do colarinho no maximo 2 mm acima da dobradica: a tampa nao raspa ao fechar
    Hc = R(hcorte + p)
    assert p >= 8, 'tampa baixa demais para o colarinho (aumente tampa=)'
    cf = 3.0                                             # (banca vinco) chanfro 3 mm a 45 graus nos 2 cantos de cima da frente (dos 2 lados do vinco)
    fr = [(0, 0), (Wf, 0), (Wf, R(Hc - cf)), (R(Wf - cf), Hc), (cf, Hc), (0, R(Hc - cf))]
    rd = R(min(10.0, 0.16 * Wf, p - 3.0))
    if rd >= 5.0:
        fr = recorte_meia_lua(fr, R(Wf / 2), Hc, rd)
    cc.add('CF', 'Frente do colarinho', 'Collar front', 'face', fr, cover=rect(0, 0, Wf, Hc))   # recorte de dedo e chanfros propositais
    ce = R(min(4.0, p / 3))                              # chanfro no canto de tras/cima das laterais (a tampa fecha sem enganchar)
    cc.add('CLE', 'Lateral do colarinho', 'Collar side', 'face', [(-Ls, 0), (0, 0), (0, R(Hc - cf)), (-cf, Hc), (R(-Ls + ce), Hc), (-Ls, R(Hc - ce))], 'CF', [(0, 0), (0, R(Hc - cf))], 90, cover=rect(-Ls, 0, 0, Hc))
    cc.add('CLD', 'Lateral do colarinho', 'Collar side', 'face', [(Wf, 0), (R(Wf + Ls), 0), (R(Wf + Ls), R(Hc - ce)), (R(Wf + Ls - ce), Hc), (R(Wf + cf), Hc), (Wf, R(Hc - cf))], 'CF', [(Wf, 0), (Wf, R(Hc - cf))], 90, cover=rect(Wf, 0, R(Wf + Ls), Hc))
    yg = R(hcorte - 4.0)                                 # cola so abaixo do corte (4 mm de margem)
    for k, x0_, x1_ in (('CF', 3.0, R(Wf - 3.0)),):        # (banca) cola so na frente: as laterais descem secas (nao raspam cola no tubo)
        gp = rect(x0_, 3.0, x1_, yg)
        if k == 'CF':   # (banca arte) janela sem cola atras da meia-lua de polegar (aparece pelo furo com a tampa fechada)
            from shapely.geometry import Point as _Pt
            _gw = _Pg(gp).difference(_Pt(R(Wf / 2), hcorte).buffer(rp + 1.0, 32))
            _gw = max(getattr(_gw, 'geoms', [_gw]), key=lambda q: q.area)
            gp = [(R(a_), R(b_)) for a_, b_ in _gw.exterior.coords[:-1]]
        cc.glue.append({'panel': k, 'target': k, 'poly': gp, 'lado': 'frente',
                        'nota': 'cola no lado impresso, so na parte de baixo: gruda por dentro da Frente/laterais do CORPO (peca 1)'})
        cc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
    vis = rect(0, R(hcorte + 1.0), Wf, Hc)                # (banca arte) area segura comeca corte + 4 mm (colarinho posicionado a mao)
    cc.art.append({'panel': 'CF', 'up3d': (0, 1, 0), 'visivel': vis, 'nota': 'aparece so com a tampa aberta (faixa acima do corte): cor, padrao ou frase curta' + (' (faixa baixa: so cor ou frase curta)' if p < 14 else '')})
    # (banca arte) laterais do colarinho tambem aparecem acima do corte inclinado das laterais do corpo
    hs = lambda s_: R(hcorte + (yh - yf) * s_ / Wl)
    cc.art.append({'panel': 'CLE', 'up3d': (0, 1, 0), 'visivel': [(-Ls, hs(Ls)), (0, hcorte), (0, Hc), (-Ls, Hc)], 'nota': 'aparece com a tampa aberta: so cor/fundo igual a frente do colarinho'})
    cc.art.append({'panel': 'CLD', 'up3d': (0, 1, 0), 'visivel': [(Wf, hcorte), (R(Wf + Ls), hs(Ls)), (R(Wf + Ls), Hc), (Wf, Hc)], 'nota': 'aparece com a tampa aberta: so cor/fundo igual a frente do colarinho'})
    cc.so_cor += ['CLE', 'CLD']
    cc.box = {'bbox': (0, Wf, 0, Hc, -Ls, 0), 'faces': ['x0', 'x1', 'z1']}
    cc.checks.append(('colarinho por fora = C - 0,5 - t (aba de cola dentro da Lateral direita)', Wf + t, C - 0.5 - t, 0.01))
    cc.checks.append(('colarinho: no maximo 2 mm acima da dobradica e 3 mm abaixo do teto da tampa', p, min(0.55 * hf, hf - 3 * t - 3.0, hf - hb + 2.0), 0.01))
    cc.cotas_h = [(-Ls, 0, '%g' % Ls), (0, Wf, '%g' % Wf), (Wf, Wf + Ls, '%g' % Ls)]
    cc.cotas_v = [(0, hcorte, '%g' % hcorte), (hcorte, Hc, '%g' % p)]
    st.pieces.append(cc)
    st.dados_extra = {'tampa_frente_mm': hf, 'tampa_verso_mm': hb, 'colarinho_acima_do_corte_mm': p}
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
