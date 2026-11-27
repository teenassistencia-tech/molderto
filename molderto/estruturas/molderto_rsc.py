# -*- coding: utf-8 -*-
"""MOLDERTO (rodada 4) - caixa de papelao de abas (familia FEFCO 02xx) com modo de aba por ponta.
Mesma geometria aprovada na E0011 (fenda 2t de fundo reto, emenda 30-40 mm recuada s/2, abas menores nos laterais).
modo de cada ponta: 'nenhuma' (aberta, FEFCO 0200), 'encontro' (0201), 'sobrepostas' (0203), 'centro' (0204: todas se encontram no meio)."""
from molderto import Piece, R, rect, fillet
from molderto_pecas import cola_recuada

CAMADAS = {'nenhuma': 0.0, 'encontro': 1.0, 'centro': 1.5, 'sobrepostas': 1.5}   # (rodada 4) centro: 2 camadas inteiras = 1,5t   # espessuras somadas ao vinco a vinco por ponta


def rsc(C, L, A, t, topo='encontro', fundo='encontro'):
    pc = Piece('caixa', 'Caixa', 'Box')
    Wc = R(C + t); Wl = R(L + t)
    Hh = R(A + (CAMADAS[topo] + CAMADAS[fundo]) * t)
    G = R(max(30, min(40, 0.12 * A + 20)))
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    ids = ['V', 'LE', 'F', 'LD']
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        pc.add(k, nm[k][0], nm[k][1], 'face', rect(x[i], 0, x[i + 1], Hh), par, ([(x[i], 0), (x[i], Hh)] if i else None), 90)
    ch = R(min(8.0, G * 0.3))
    s = R(max(4.0, 2 * t))
    y_a = R(s / 2) if fundo != 'nenhuma' else 2.0          # emenda recua s/2 onde ha fenda de aba
    y_b = R(Hh - s / 2) if topo != 'nenhuma' else R(Hh - 2.0)
    gp = [(0, y_a), (-G, y_a + ch), (-G, y_b - ch), (0, y_b)]
    pc.add('COLA', 'Aba de emenda', 'Manufacturer joint', 'glue', gp, 'V', [(0, y_a), (0, y_b)], 90)
    gc = cola_recuada(gp, [(0, y_a), (0, y_b)], R(t + 1.0))
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola ou grampo; gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'emenda (cola/grampo)', 'tipo': 'proibido'})
    alt = {}
    for suf, y0, sg, modo, nome in (('T', Hh, 1, topo, ('Aba do topo', 'Top flap')), ('B', 0.0, -1, fundo, ('Aba do fundo', 'Bottom flap'))):
        if modo == 'nenhuma':
            continue
        if modo == 'centro':
            hmin = R(Wc / 2 - 1.0); hmaj = R(Wl / 2 - 1.0 + t / 2)   # (rodada 4) maiores + t/2: dobra externa gasta ~t, vao real ~2 mm
        elif modo == 'sobrepostas':
            hmin = R(Wl / 2); hmaj = R(Wl - t)
        else:
            hmin = R(Wl / 2); hmaj = R(Wl / 2 - 1.0)
        alt[suf] = (hmin, hmaj)
        for i, k in enumerate(ids):
            a0 = R(x[i] + s / 2); b0 = R(x[i + 1] - s / 2)
            h = hmaj if k in ('V', 'F') else hmin
            pts = [(a0, y0), (b0, y0), (b0, R(y0 + sg * h)), (a0, R(y0 + sg * h))]
            # (rodada 4) a tentativa de meia-lua por fillet foi reprovada (corte tangente sobre o vinco): volta o fundo reto aprovado na E0011
            pc.add(suf + k, nome[0] + (' maior' if k in ('V', 'F') else ' menor'), nome[1] + (' (major)' if k in ('V', 'F') else ' (minor)'),
                   'flap', pts, k, [(a0, y0), (b0, y0)], 90)
        if suf == 'B' or modo == 'encontro' or modo == 'centro':
            pc.so_cor += [suf + 'F', suf + 'V']
        pc.no_art += [{'poly': pc.panels[suf + k].pts, 'motivo': 'aba interna (menor) fica escondida sob as maiores', 'tipo': 'escondido_aceita_sangria'} for k in ('LE', 'LD')]
    for k in ids:
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    faces = ['x0', 'x1', 'z0', 'z1'] + (['y1'] if topo != 'nenhuma' else []) + (['y0'] if fundo != 'nenhuma' else [])
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': faces}
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('altura vinco a vinco = A + camadas x t', Hh, A + (CAMADAS[topo] + CAMADAS[fundo]) * t, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[4] + G, G + 2 * Wc + 2 * Wl - t, 0.01)]
    hT = max(alt.get('T', (0, 0))); hB = max(alt.get('B', (0, 0)))
    pc.checks.append(('altura planificada = altura + abas do topo + abas do fundo', pc.bounds()[3] - pc.bounds()[1], Hh + hT + hB, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % (x[4] - x[3]))]
    pc.cotas_v = ([(-hB, 0, '%g' % hB)] if hB else []) + [(0, Hh, '%g' % Hh)] + ([(Hh, Hh + hT, '%g' % hT)] if hT else [])
    return pc, {'Wc': Wc, 'Wl': Wl, 'Hh': Hh, 'G': G, 's': s, 'alt': alt}


def corpo_ondulado(pc, C, L, A, t, bot, top, chanfro_base=None, recuo_b=2.0, recuo_t=2.0):
    """(27/11, rodada 1) Corpo colado de 4 paineis em ondulado: emenda | V | LE | F | LD.
    Igual a molderto_pecas.corpo_tubo (cartao), mas com aba de emenda 30-40 mm e cola recuada t + 1 (licao da rodada 4).
    bot/top = nivel y do vinco de baixo/cima de cada painel. recuo_b/recuo_t = recuo da emenda nas pontas (s/2 quando ha fenda de aba)."""
    Wc = R(C + t); Wl = R(L + t)
    G = R(max(30, min(40, 0.12 * A + 20)))
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    ids = ['V', 'LE', 'F', 'LD']
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        ax = None
        if i:
            ax = [(x[i], max(bot[k], bot[par])), (x[i], min(top[k], top[par]))]
        pc.add(k, nm[k][0], nm[k][1], 'face', rect(x[i], bot[k], x[i + 1], top[k]), par, ax, 90)
    yb = R(max(bot['V'], bot['LD']) + recuo_b); yt = R(min(top['V'], top['LD']) - recuo_t)
    ch = R(min(8.0, G * 0.3))
    gp = [(0, yb), (-G, R(yb + (ch if chanfro_base is None else G + chanfro_base))), (-G, R(yt - ch)), (0, yt)]
    pc.add('COLA', 'Aba de emenda', 'Manufacturer joint', 'glue', gp, 'V', [(0, yb), (0, yt)], 90)
    gc = cola_recuada(gp, [(0, yb), (0, yt)], R(t + 1.0))
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola (PVA/hot-melt) ou grampo; gruda por dentro da Lateral direita (lado impresso da aba sem verniz)'})
    pc.no_art.append({'poly': gc, 'motivo': 'emenda (cola/grampo)', 'tipo': 'proibido'})
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[4] + G, G + 2 * Wc + 2 * Wl - t, 0.01)]
    return x, Wc, Wl, G


def abas_rsc(pc, x, Hh, t, modo='encontro', y_lat=None):
    """(27/11) Abas de topo estilo FEFCO 0201/0203 (fenda 2t de fundo reto) sobre um corpo ja montado. y_lat = nivel do vinco das laterais (default Hh)."""
    s = R(max(4.0, 2 * t)); Wc = R(x[1] - x[0]); Wl = R(x[2] - x[1])
    if modo == 'sobrepostas':
        hmin = R(Wl / 2); hmaj = R(Wl - t)
    else:
        hmin = R(Wl / 2); hmaj = R(Wl / 2 - min(1.0, t / 2))    # vao no encontro: 2 mm (onda B) / 1,5 mm (onda E)
    ids = ['V', 'LE', 'F', 'LD']
    for i, k in enumerate(ids):
        a0 = R(x[i] + s / 2); b0 = R(x[i + 1] - s / 2)
        y0 = Hh if (k in ('V', 'F') or y_lat is None) else y_lat
        h = hmaj if k in ('V', 'F') else hmin
        pc.add('T' + k, 'Aba do topo' + (' maior' if k in ('V', 'F') else ' menor'), 'Top flap' + (' (major)' if k in ('V', 'F') else ' (minor)'),
               'flap', rect(a0, y0, b0, y0 + h), k, [(a0, y0), (b0, y0)], 90)
    pc.so_cor += ['TF', 'TV']    # encontro: emenda no meio; sobrepostas: a ordem de fechar decide qual fica por fora -> so cor nas duas
    pc.no_art += [{'poly': pc.panels['T' + k].pts, 'motivo': 'aba interna (menor) fica escondida sob as maiores', 'tipo': 'escondido_aceita_sangria'} for k in ('LE', 'LD')]
    return s, hmin, hmaj
